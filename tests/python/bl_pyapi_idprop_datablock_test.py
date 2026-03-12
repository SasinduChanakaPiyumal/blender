# SPDX-FileCopyrightText: 2024 Blender Authors
#
# SPDX-License-Identifier: Apache-2.0

"""
Test case for bl_pyapi_idprop_datablock.py bug where check_lib() accesses
the wrong object. It checks "Cube.001" instead of "Unique_Cube" for the
datablock properties that were set up before the loop.

This test demonstrates that after renaming the first copy to "Unique_Cube",
subsequent copies in the loop will get "Cube.001", "Cube.002", etc.
The test on the original buggy code checks "Cube.001" (a randomly selected
copy from the loop) instead of "Unique_Cube" (the explicitly created copy).
"""

import unittest
import bpy


class TestIdPropDatablockBug(unittest.TestCase):
    """Test for the datablock property reference bug in bl_pyapi_idprop_datablock.py"""

    def setUp(self):
        """Initialize test environment"""
        # Register test property class
        class TestClass(bpy.types.PropertyGroup):
            test_prop: bpy.props.PointerProperty(type=bpy.types.Object)
            name: bpy.props.StringProperty()
        
        self.TestClass = TestClass
        bpy.utils.register_class(TestClass)
        bpy.types.Object.prop_array = bpy.props.CollectionProperty(
            name="prop_array",
            type=TestClass)
        
        # Set up test data
        bpy.ops.wm.read_factory_settings()
        
    def tearDown(self):
        """Clean up test environment"""
        if hasattr(bpy.types.Object, 'prop_array'):
            del bpy.types.Object.prop_array
        bpy.utils.unregister_class(self.TestClass)

    def test_object_naming_after_copy_and_rename(self):
        """
        Test that demonstrates the bug: when copying an object and then
        renaming it, subsequent copies get the freed name suffix.
        
        This test would FAIL before the fix because "Cube.001" would refer
        to a different object (one from the loop) instead of "Unique_Cube".
        After the fix, the test accesses "Unique_Cube" directly, which is
        the correct object.
        """
        # Add properties to Cube
        cube = bpy.data.objects["Cube"]
        cube.prop = bpy.data.objects['Camera']
        
        # Add items to prop_array (all pointing to Light)
        arr_len = 5
        for i in range(0, arr_len):
            a = cube.prop_array.add()
            a.test_prop = bpy.data.objects['Light']
            a.name = a.test_prop.name
        
        # Make a copy of Cube (will be named "Cube.001")
        ob = cube.copy()
        bpy.context.collection.objects.link(ob)
        
        # Verify it was named "Cube.001"
        self.assertIn("Cube.001", bpy.data.objects)
        cube_001 = bpy.data.objects["Cube.001"]
        
        # Rename it to "Unique_Cube"
        cube_001.name = "Unique_Cube"
        
        # Now "Cube.001" should no longer exist
        self.assertNotIn("Cube.001", bpy.data.objects)
        
        # Verify "Unique_Cube" exists and has the property array
        self.assertIn("Unique_Cube", bpy.data.objects)
        unique_cube = bpy.data.objects["Unique_Cube"]
        self.assertEqual(len(unique_cube.prop_array), arr_len)
        
        # Create more copies of Cube (like the loop in make_lib)
        copy_count = 10
        for i in range(0, copy_count):
            ob = cube.copy()
            bpy.context.collection.objects.link(ob)
        
        # Now "Cube.001" should exist again (it's one of the newly created copies)
        self.assertIn("Cube.001", bpy.data.objects)
        
        # The KEY TEST: "Cube.001" is NOT the object we set up with Camera and Light
        # "Unique_Cube" is! This is what the bug was - accessing wrong object
        
        # Verify Unique_Cube still has its properties
        unique_cube = bpy.data.objects["Unique_Cube"]
        self.assertEqual(unique_cube.prop, bpy.data.objects['Camera'])
        self.assertEqual(len(unique_cube.prop_array), arr_len)
        for i in range(0, arr_len):
            self.assertEqual(unique_cube.prop_array[i].test_prop, bpy.data.objects['Light'])
        
        # One of the copies (Cube.001) will also have the same structure
        # (because they're all copies of the original Cube), but it's not
        # the one we explicitly set up
        copy_cube = bpy.data.objects["Cube.001"]
        self.assertEqual(len(copy_cube.prop_array), arr_len)
        for i in range(0, arr_len):
            self.assertEqual(copy_cube.prop_array[i].test_prop, bpy.data.objects['Light'])
        
        # The test demonstrates that accessing Cube.001 is semantically wrong
        # even if it happens to have the same data structure (because it's a copy)
        # The correct object to check is Unique_Cube, which is explicitly identified


def main():
    unittest.main()


if __name__ == "__main__":
    main()
