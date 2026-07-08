# service_factory.py

class ServiceFactory:
    @staticmethod
    def create_service(service_name):
        if service_name == "auth":
            return "Authentication Service"
        elif service_name == "processing":
            return "Processing Service"
        elif service_name == "data":
            return "Data Service"
        else:
            raise ValueError("Unknown service")