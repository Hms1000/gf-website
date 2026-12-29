from .models import EventLog

def log_event(
    application,
    event_type,
    event_data=None,
    actor_type=EventLog.ActorType.SYSTEM,
    actor_user=None,
):
    return EventLog.objects.create(
        application=application,
        event_type=event_type,
        event_data=event_data or {},
        actor_type=actor_type,
        actor_user=actor_user,
    )