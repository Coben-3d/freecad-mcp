"""
Bridge module for interfacing with FreeCAD.

This module handles all direct interactions with FreeCAD, including:
- Detecting FreeCAD installation
- Importing FreeCAD modules
- Managing documents
- Creating objects
- Exporting files
"""

import sys
import os
import logging
from typing import Optional, Dict, Any, Union, Tuple
from pathlib import Path

logger = logging.getLogger(__name__)


class FreeCADBridge:
    """Bridge class for communicating with FreeCAD."""

    def __init__(self, freecad_app_path: str = "/Applications/FreeCAD.app"):
        """
        Initialize the FreeCAD bridge and import FreeCAD modules.

        Args:
            freecad_app_path: Path to FreeCAD application bundle
        """
        self.freecad_app_path = freecad_app_path
        self.FreeCAD = None
        self.Part = None
        self.document = None
        self._connected = False

        # Automatically connect on initialization
        self.connect()

    def connect(self) -> bool:
        """
        Connect to FreeCAD by detecting installation and importing modules.

        Returns:
            bool: True if connection successful, False otherwise

        Raises:
            ImportError: If FreeCAD cannot be imported
        """
        if self._connected:
            logger.info("Already connected to FreeCAD")
            return True

        logger.info(f"Connecting to FreeCAD at: {self.freecad_app_path}")

        # Check if FreeCAD is already in the path
        try:
            import FreeCAD
            import Part
            self.FreeCAD = FreeCAD
            self.Part = Part
            self._connected = True
            logger.info("FreeCAD imported successfully from existing path")
            return True
        except ImportError:
            pass

        # Build list of paths to try based on provided app path
        freecad_paths = []

        # Add paths derived from freecad_app_path
        if self.freecad_app_path:
            app_path = Path(self.freecad_app_path)
            freecad_paths.extend([
                str(app_path / "Contents" / "Resources" / "lib"),
                str(app_path / "Contents" / "lib"),
            ])

        # Add common system paths
        freecad_paths.extend([
            "/Applications/FreeCAD.app/Contents/Resources/lib",
            "/Applications/FreeCAD.app/Contents/lib",
            "/usr/local/lib/freecad/lib",
            "/usr/local/lib/freecad-daily/lib"
        ])

        for path in freecad_paths:
            if os.path.exists(path):
                logger.info(f"Found FreeCAD at: {path}")
                if path not in sys.path:
                    sys.path.append(path)
                try:
                    import FreeCAD
                    import Part
                    self.FreeCAD = FreeCAD
                    self.Part = Part
                    self._connected = True
                    logger.info("FreeCAD imported successfully")
                    return True
                except ImportError as e:
                    logger.warning(f"Failed to import FreeCAD from {path}: {e}")
                    continue

        error_msg = (
            f"FreeCAD not found at {self.freecad_app_path}. "
            "Please install FreeCAD from https://www.freecad.org/ "
            "or ensure it's installed at /Applications/FreeCAD.app"
        )
        logger.error(error_msg)
        raise ImportError(error_msg)

    def create_document(self, name: str = "Unnamed") -> Any:
        """
        Create a new FreeCAD document.

        Args:
            name: Name for the document (default: "Unnamed")

        Returns:
            Any: The created FreeCAD document object

        Raises:
            RuntimeError: If not connected to FreeCAD
        """
        if not self._connected or self.FreeCAD is None:
            raise RuntimeError("Not connected to FreeCAD. Call connect() first.")

        # Close existing document if any
        if self.document is not None:
            logger.info(f"Closing existing document: {self.document.Name}")
            self.close_document()

        self.document = self.FreeCAD.newDocument(name)
        logger.info(f"Created new FreeCAD document: {name}")
        return self.document

    def get_active_document(self) -> Any:
        """
        Get the currently active FreeCAD document.

        Returns:
            Any: The active FreeCAD document, or None if no document is open

        Raises:
            RuntimeError: If not connected to FreeCAD
        """
        if not self._connected or self.FreeCAD is None:
            raise RuntimeError("Not connected to FreeCAD. Call connect() first.")

        return self.document

    def _ensure_document(self) -> None:
        """Ensure a FreeCAD document is open, creating one if necessary."""
        if self.document is None:
            self.document = self.create_document("MCP_Document")

    def _position_to_vector(self, position: Union[Dict[str, float], Tuple[float, float, float], None]) -> Any:
        """
        Convert position to FreeCAD Vector.

        Args:
            position: Position as dict {"x": x, "y": y, "z": z} or tuple (x, y, z)

        Returns:
            FreeCAD Vector or None
        """
        if position is None:
            return None

        if isinstance(position, dict):
            x = position.get("x", 0.0)
            y = position.get("y", 0.0)
            z = position.get("z", 0.0)
            return self.FreeCAD.Vector(x, y, z)
        elif isinstance(position, (tuple, list)) and len(position) == 3:
            return self.FreeCAD.Vector(position[0], position[1], position[2])
        else:
            logger.warning(f"Invalid position format: {position}, using origin")
            return None

    def create_box(
        self,
        length: float = 10.0,
        width: float = 10.0,
        height: float = 10.0,
        position: Union[Dict[str, float], Tuple[float, float, float], None] = None
    ) -> str:
        """
        Create a box in FreeCAD.

        Args:
            length: Box length (X dimension)
            width: Box width (Y dimension)
            height: Box height (Z dimension)
            position: Optional position as dict {"x": x, "y": y, "z": z} or tuple (x, y, z)

        Returns:
            str: Name of the created object
        """
        self._ensure_document()

        box = self.document.addObject("Part::Box", "Box")
        box.Length = length
        box.Width = width
        box.Height = height

        vector = self._position_to_vector(position)
        if vector:
            box.Placement.Base = vector

        self.document.recompute()
        logger.info(f"Created box: {box.Name} ({length}x{width}x{height})")
        return box.Name

    def create_cylinder(
        self,
        radius: float = 5.0,
        height: float = 10.0,
        position: Union[Dict[str, float], Tuple[float, float, float], None] = None
    ) -> str:
        """
        Create a cylinder in FreeCAD.

        Args:
            radius: Cylinder radius
            height: Cylinder height
            position: Optional position as dict {"x": x, "y": y, "z": z} or tuple (x, y, z)

        Returns:
            str: Name of the created object
        """
        self._ensure_document()

        cylinder = self.document.addObject("Part::Cylinder", "Cylinder")
        cylinder.Radius = radius
        cylinder.Height = height

        vector = self._position_to_vector(position)
        if vector:
            cylinder.Placement.Base = vector

        self.document.recompute()
        logger.info(f"Created cylinder: {cylinder.Name} (r={radius}, h={height})")
        return cylinder.Name

    def create_sphere(
        self,
        radius: float = 5.0,
        position: Union[Dict[str, float], Tuple[float, float, float], None] = None
    ) -> str:
        """
        Create a sphere in FreeCAD.

        Args:
            radius: Sphere radius
            position: Optional position as dict {"x": x, "y": y, "z": z} or tuple (x, y, z)

        Returns:
            str: Name of the created object
        """
        self._ensure_document()

        sphere = self.document.addObject("Part::Sphere", "Sphere")
        sphere.Radius = radius

        vector = self._position_to_vector(position)
        if vector:
            sphere.Placement.Base = vector

        self.document.recompute()
        logger.info(f"Created sphere: {sphere.Name} (r={radius})")
        return sphere.Name

    def export_file(self, filepath: str, format: str) -> str:
        """
        Export the current document to a file.

        Args:
            filepath: Output file path
            format: Export format (step, stl, obj)

        Returns:
            str: Success message with file path

        Raises:
            ValueError: If no document is open or format is invalid
        """
        if self.document is None:
            raise ValueError("No FreeCAD document is open")

        if not self.document.Objects:
            raise ValueError("Document is empty, nothing to export")

        # Ensure filepath has correct extension
        filepath = str(Path(filepath).resolve())
        format = format.lower()

        if not filepath.endswith(f".{format}"):
            filepath = f"{filepath}.{format}"

        # Get all objects in the document
        objects = self.document.Objects

        try:
            if format == "step" or format == "stp":
                import Import
                Import.export(objects, filepath)
            elif format == "stl":
                import Mesh
                mesh = self.FreeCAD.ActiveDocument.addObject("Mesh::Feature", "Mesh")
                shape_objects = [obj for obj in objects if hasattr(obj, "Shape")]
                if not shape_objects:
                    raise ValueError("No objects with Shape found for STL export")
                # Merge all shapes
                shapes = [obj.Shape for obj in shape_objects]
                if len(shapes) == 1:
                    mesh.Mesh = shapes[0].mesh()
                else:
                    compound = self.Part.makeCompound(shapes)
                    mesh.Mesh = compound.mesh()
                mesh.Mesh.write(filepath)
                self.document.removeObject(mesh.Name)
            elif format == "obj":
                import Mesh
                mesh = self.FreeCAD.ActiveDocument.addObject("Mesh::Feature", "Mesh")
                shape_objects = [obj for obj in objects if hasattr(obj, "Shape")]
                if not shape_objects:
                    raise ValueError("No objects with Shape found for OBJ export")
                # Merge all shapes
                shapes = [obj.Shape for obj in shape_objects]
                if len(shapes) == 1:
                    mesh.Mesh = shapes[0].mesh()
                else:
                    compound = self.Part.makeCompound(shapes)
                    mesh.Mesh = compound.mesh()
                mesh.Mesh.write(filepath)
                self.document.removeObject(mesh.Name)
            else:
                raise ValueError(f"Unsupported format: {format}")

            logger.info(f"Exported document to: {filepath}")
            return f"Successfully exported to {filepath}"

        except Exception as e:
            logger.error(f"Export failed: {e}")
            raise ValueError(f"Export failed: {str(e)}")

    def save_document(self, filepath: str) -> bool:
        """
        Save the current document to a FreeCAD file.

        Args:
            filepath: Path to save the .FCStd file

        Returns:
            bool: True if save was successful

        Raises:
            ValueError: If no document is open
            RuntimeError: If save fails
        """
        if self.document is None:
            raise ValueError("No document is open to save")

        # Ensure filepath has .FCStd extension
        filepath = str(Path(filepath).resolve())
        if not filepath.endswith(".FCStd"):
            filepath = f"{filepath}.FCStd"

        try:
            self.document.saveAs(filepath)
            logger.info(f"Saved document to: {filepath}")
            return True
        except Exception as e:
            error_msg = f"Failed to save document: {str(e)}"
            logger.error(error_msg)
            raise RuntimeError(error_msg)

    def export_step(self, filepath: str) -> bool:
        """
        Export the current document to STEP format.

        Args:
            filepath: Output file path

        Returns:
            bool: True if export was successful

        Raises:
            ValueError: If no document is open or document is empty
        """
        try:
            self.export_file(filepath, "step")
            return True
        except Exception as e:
            logger.error(f"STEP export failed: {e}")
            raise

    def export_stl(self, filepath: str) -> bool:
        """
        Export the current document to STL format.

        Args:
            filepath: Output file path

        Returns:
            bool: True if export was successful

        Raises:
            ValueError: If no document is open or document is empty
        """
        try:
            self.export_file(filepath, "stl")
            return True
        except Exception as e:
            logger.error(f"STL export failed: {e}")
            raise

    def close_document(self) -> None:
        """Close the current document without saving."""
        if self.document:
            self.FreeCAD.closeDocument(self.document.Name)
            self.document = None
            logger.info("Closed FreeCAD document")
