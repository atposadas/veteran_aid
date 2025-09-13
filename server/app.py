from models.healthcare import Healthcare
from models.housing import Housing
from models.jobs import Jobs
from common.core import app, manager



import routes.views

with app.app_context():
    manager.create_api(Healthcare)
    manager.create_api(Housing)
    manager.create_api(Jobs)

if __name__ == "__main__":
    app.run(port=5000, debug=True);
