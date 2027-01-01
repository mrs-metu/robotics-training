cmake_minimum_required(VERSION 3.16)
project(mrs_models)
find_package(ament_cmake REQUIRED)
file(GLOB descriptions CONFIGURE_DEPENDS "diff_drive.xml" "*.urdf" "*.yaml")
install(FILES ${descriptions} MODEL_LICENSES.txt SHA256SUMS fetch_models.py
        DESTINATION share/${PROJECT_NAME})
install(DIRECTORY meshes DESTINATION share/${PROJECT_NAME})
ament_package()
