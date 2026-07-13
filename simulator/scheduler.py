''' This is exactly the SIP '''

import random
from config.settings import MAX_CALL_ARRIVAL_DELAY

def completed_call(env, session, logger):

    session.start_time = env.now
    session.state="REGISTERING"

    logger.log(env.now, session.session_id, "REGISTER", f"{session.caller_id} registering to SIP server")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "REGISTER_OK", "200 OK received")

    session.state="CALLING"
    yield env.timeout(1)

    logger.log(env.now, session.session_id, "INVITE", f"{session.caller_id} calling {session.callee_id}")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "100_TRYING", "Call being processed")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "180_RINGING", "Destination is ringing")

    yield env.timeout(2)

    logger.log(env.now, session.session_id, "200_OK", "Call accepted")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "ACK", "Call established")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "MEDIA_START", f"{session.codec} over {session.media_protocol}")

    media_duration = random.randint(60, 600)  
    yield env.timeout(media_duration)

    logger.log(env.now, session.session_id, "MEDIA_STOP", "Voice stream ended")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "BYE", "Normal call termination")

    session.end_time = env.now
    session.duration = session.end_time - session.start_time
    session.call_outcome = "Completed"
    session.state="COMPLETED"

# Busy Call

def busy_call(env, session, logger):

    session.start_time = env.now

    logger.log(env.now, session.session_id, "REGISTER", f"{session.caller_id} registering to SIP server")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "REGISTER_OK", "200 OK received")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "INVITE", f"{session.caller_id} calling {session.callee_id}")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "100_TRYING", "Call being processed")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "180_RINGING", "Destination is ringing")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "486_BUSY_HERE", f"{session.callee_id} is busy")

    session.end_time = env.now
    session.duration = 0
    session.call_outcome = "Busy"
    session.state = "ENDED"

#Rejected Scenario

def rejected_call(env, session, logger):

    session.start_time = env.now
    
    logger.log(env.now, session.session_id, "REGISTER", f"{session.caller_id} registering to SIP server")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "INVITE", f"{session.caller_id} calling {session.callee_id}")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "603_DECLINE", f"{session.callee_id} rejected the call")

    session.end_time = env.now
    session.duration = 0
    session.call_outcome = "Rejected"
    session.state = "ENDED"

#Failed Scenario

def failed_call(env, session, logger):

    session.start_time = env.now

    logger.log(env.now, session.session_id, "REGISTER", f"{session.caller_id} registering to SIP server")

    yield env.timeout(1)

    logger.log(env.now, session.session_id,  "401_UNAUTHORIZED", "Authentication failed")

    
    session.end_time = env.now
    session.duration = 0
    session.call_outcome = "Failed"
    session.state = "FAILED"

#No Answer

def no_answer_call(env, session, logger):

    session.start_time = env.now

    logger.log(env.now, session.session_id, "REGISTER", f"{session.caller_id} registering to SIP server")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "INVITE", f"{session.caller_id} calling {session.callee_id}")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "180_RINGING", "Destination is ringing")

    yield env.timeout(15)

    logger.log(env.now, session.session_id, "REQUEST_TIMEOUT", "No response from callee")

    session.end_time = env.now
    session.duration = 0
    session.call_outcome = "No Answer"
    session.state = "ENDED"

#Dropped Call

def dropped_call(env, session, logger):

    session.start_time = env.now

    logger.log(env.now, session.session_id, "REGISTER", f"{session.caller_id} registering to SIP server")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "REGISTER_OK", "200 OK received")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "INVITE", f"{session.caller_id} calling {session.callee_id}")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "200_OK", "Call accepted")

    yield env.timeout(1)

    logger.log(env.now, session.session_id, "MEDIA_START", f"{session.codec} over {session.media_protocol}")

    yield env.timeout(12)

    logger.log(env.now, session.session_id, "HIGH_PACKET_LOSS", "Packet loss exceeded threshold")

    logger.log(env.now, session.session_id, "CALL_DROPPED", "Call disconnected unexpectedly")

    session.end_time = env.now
    session.duration = session.end_time - session.start_time
    session.call_outcome = "Dropped"
    session.state = "ENDED"

# ----------------------------------------------------
# SCENARIO DISPATCH TABLE
# ----------------------------------------------------

SCENARIO_HANDLERS = {
    "COMPLETED": completed_call,
    "BUSY": busy_call,
    "FAILED": failed_call,
    "REJECTED": rejected_call,
    "NO_ANSWER": no_answer_call,
    "DROPPED": dropped_call,
}



def schedule_call(env, session, logger, handler):
    """
    Schedule a call after a random arrival delay.
    """

    # Random arrival between 0 and MAX_CALL_ARRIVAL_DELAY seconds
    arrival_delay = random.randint(0, MAX_CALL_ARRIVAL_DELAY)

    yield env.timeout(arrival_delay)

    yield env.process(

        handler(

            env,

            session,

            logger

        )

    )