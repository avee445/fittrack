class FitTrackError(Exception):
    """שגיאה כללית של המערכת"""
    pass

class NotFoundError(FitTrackError):
    """כשלא מוצאים אובייקט ב-DB"""
    def __init__(self, resource, resource_id):
        self.message = f"{resource} with id {resource_id} not found"
        super().__init__(self.message)

class BusinessRuleError(FitTrackError):
    """שגיאה לוגית (למשל: אין מקום בשיעור, מנוי פג תוקף)"""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)