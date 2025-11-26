from models.karyawan_model import KaryawanModel
from views.karyawan_view import KaryawanView
from controllers.karyawan_controller import KaryawanController

model = KaryawanModel()
view = KaryawanView()
controller = KaryawanController(model, view)

if __name__ == "__main__":
    controller.menu()
