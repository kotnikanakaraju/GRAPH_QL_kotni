import strawberry 

from app.features.engagement_features import(
    avg_session_duration,
    active_minutes_today
)

@strawberry.type
class UserEngagementFatures:
    avg_session_duration:float 
    active_minutes_today:float 

@strawberry.type 
class EngagementQuery:
    @strawberry.field 
    def user_engagement(self,user_id:int)->UserEngagementFatures:
        return UserEngagementFatures(
            avg_session_duration=avg_session_duration(user_id),
            active_minutes_today=active_minutes_today(user_id)
        )