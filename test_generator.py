import os
import shutil
import tempfile
import unittest
from generator.engine import create_project, scaffold_resource
from main import build_parser

class TestRestGenerator(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def test_create_fastapi_project(self):
        project_dir = os.path.join(self.temp_dir, "test_api")
        files = create_project(
            target_dir=project_dir,
            name="test_api",
            framework="fastapi",
            database="sqlite",
            auth=True,
            docker=True,
        )

        self.assertTrue(os.path.exists(os.path.join(project_dir, "main.py")))
        self.assertTrue(os.path.exists(os.path.join(project_dir, "app", "database.py")))
        self.assertTrue(os.path.exists(os.path.join(project_dir, "app", "models.py")))
        self.assertTrue(os.path.exists(os.path.join(project_dir, "app", "schemas.py")))
        self.assertTrue(os.path.exists(os.path.join(project_dir, "app", "routers", "items.py")))
        self.assertTrue(os.path.exists(os.path.join(project_dir, "Dockerfile")))
        self.assertTrue(os.path.exists(os.path.join(project_dir, "tests", "test_api.py")))
        self.assertGreater(len(files), 5)

    def test_scaffold_resource(self):
        project_dir = os.path.join(self.temp_dir, "test_api")
        create_project(target_dir=project_dir, name="test_api")

        resource_files = scaffold_resource(target_dir=project_dir, resource_name="product")
        self.assertTrue(os.path.exists(os.path.join(project_dir, "app", "routers", "product.py")))
        self.assertIn("app/routers/product.py", resource_files)

    def test_parser_building(self):
        parser = build_parser()
        self.assertIsNotNone(parser)
        args = parser.parse_args(["create", "-n", "demo_api", "-f", "fastapi"])
        self.assertEqual(args.name, "demo_api")
        self.assertEqual(args.framework, "fastapi")

if __name__ == "__main__":
    unittest.main()
