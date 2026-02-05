"""
Example usage of the FreeCAD Bridge.

This demonstrates all the features of the enhanced bridge.
Requires FreeCAD to be installed to run.
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from freecad_mcp.freecad_bridge import FreeCADBridge


def example_basic_usage():
    """Example 1: Basic usage with default path."""
    print("=" * 60)
    print("Example 1: Basic Usage")
    print("=" * 60)

    # Initialize bridge with default path
    bridge = FreeCADBridge()

    # Create a new document
    doc = bridge.create_document("MyPart")
    print(f"Created document: {doc.Name}")

    # Create a box
    box = bridge.create_box(10, 20, 30)
    print(f"Created box: {box}")

    # Close without saving
    bridge.close_document()
    print("Document closed")


def example_custom_path():
    """Example 2: Using custom FreeCAD path."""
    print("\n" + "=" * 60)
    print("Example 2: Custom Path")
    print("=" * 60)

    # Initialize with custom path
    bridge = FreeCADBridge(freecad_app_path="/Applications/FreeCAD.app")

    # Connect is called automatically in __init__
    print(f"Connected to FreeCAD: {bridge._connected}")


def example_position_formats():
    """Example 3: Different position formats."""
    print("\n" + "=" * 60)
    print("Example 3: Position Formats")
    print("=" * 60)

    bridge = FreeCADBridge()
    bridge.create_document("PositionTest")

    # Using dict format
    box = bridge.create_box(
        length=10, width=20, height=30,
        position={"x": 0, "y": 0, "z": 0}
    )
    print(f"Box with dict position: {box}")

    # Using tuple format
    cylinder = bridge.create_cylinder(
        radius=5, height=40,
        position=(20, 0, 0)
    )
    print(f"Cylinder with tuple position: {cylinder}")

    # No position (defaults to origin)
    sphere = bridge.create_sphere(radius=8)
    print(f"Sphere at origin: {sphere}")

    bridge.close_document()


def example_complete_workflow():
    """Example 4: Complete workflow with save and export."""
    print("\n" + "=" * 60)
    print("Example 4: Complete Workflow")
    print("=" * 60)

    bridge = FreeCADBridge()

    # Create document
    doc = bridge.create_document("CompleteExample")

    # Create multiple objects
    print("Creating objects...")
    box = bridge.create_box(50, 30, 20, position=(0, 0, 0))
    cylinder = bridge.create_cylinder(10, 50, position=(30, 40, 0))
    sphere = bridge.create_sphere(15, position=(60, 60, 0))

    print(f"Created: {box}, {cylinder}, {sphere}")

    # Get active document
    active_doc = bridge.get_active_document()
    print(f"Active document: {active_doc.Name}")
    print(f"Objects in document: {len(active_doc.Objects)}")

    # Save document
    save_path = "/tmp/example.FCStd"
    bridge.save_document(save_path)
    print(f"Saved to: {save_path}")

    # Export to STEP
    step_path = "/tmp/example.step"
    bridge.export_step(step_path)
    print(f"Exported STEP: {step_path}")

    # Export to STL
    stl_path = "/tmp/example.stl"
    bridge.export_stl(stl_path)
    print(f"Exported STL: {stl_path}")

    # Export using generic method
    obj_path = "/tmp/example.obj"
    bridge.export_file(obj_path, "obj")
    print(f"Exported OBJ: {obj_path}")

    # Close
    bridge.close_document()
    print("Document closed")


def example_error_handling():
    """Example 5: Error handling."""
    print("\n" + "=" * 60)
    print("Example 5: Error Handling")
    print("=" * 60)

    bridge = FreeCADBridge()

    # Try to export without creating objects
    try:
        bridge.export_step("/tmp/empty.step")
    except ValueError as e:
        print(f"Caught expected error: {e}")

    # Try to save without a document
    try:
        bridge.save_document("/tmp/test.FCStd")
    except ValueError as e:
        print(f"Caught expected error: {e}")


def main():
    """Run all examples."""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "FreeCAD Bridge Usage Examples" + " " * 19 + "║")
    print("╚" + "=" * 58 + "╝")

    try:
        # Run examples
        example_basic_usage()
        example_custom_path()
        example_position_formats()
        example_complete_workflow()
        example_error_handling()

        print("\n" + "=" * 60)
        print("All examples completed successfully!")
        print("=" * 60)

    except ImportError as e:
        print("\n" + "=" * 60)
        print("⚠ FreeCAD not available")
        print("=" * 60)
        print(f"Error: {e}")
        print("\nTo run these examples, please install FreeCAD:")
        print("https://www.freecad.org/")

    except Exception as e:
        print("\n" + "=" * 60)
        print("✗ Example failed")
        print("=" * 60)
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
