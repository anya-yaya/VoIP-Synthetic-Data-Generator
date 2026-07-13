import simpy
from config.settings import NUMBER_OF_USERS, NUMBER_OF_CALLS
from models.user import User
from simulator.protocol_codec_engine import ProtocolCodecEngine
from utils.ip_generator import generate_ip
from simulator.event_logger import EventLogger
from simulator.engine import SimulationEngine
from config.scenarios import choose_scenario
from simulator.scheduler import SCENARIO_HANDLERS, schedule_call
from simulator.call_generator import CallGenerator
from simulator.dependency_engine import DependencyEngine
from simulator.session_repository import SessionRepository
from simulator.statistics import Statistics

#---USER REGISTRATION PROCESS---

def register(env,user):

    print(f"[{env.now}] {user.user_id} Registering")

    user.state="REGISTERING"

    yield env.timeout(2)

    user.state="IDLE"

    print(f"[{env.now}] {user.user_id} Registered")

#---create users---

users=[]

for i in range(NUMBER_OF_USERS):

    users.append(

        User(

            user_id=f"User_{i+1:03}",

            ip_address=generate_ip()

        )

    )
print(f"Users Created : {len(users)}")

print()

print("Users")

for u in users:

    print(u)

# ---REGISTER USERS---

env=simpy.Environment()

for user in users:

    env.process(register(env,user))

env.run()

#---INITIALIZE COMPONENTS---

logger = EventLogger()

engine = SimulationEngine()

generator = CallGenerator(users)

protocol_engine = ProtocolCodecEngine()

dependency_engine = DependencyEngine()

repository = SessionRepository()

sessions =[]

#--- Create and Shedule Calls ---

for i in range(NUMBER_OF_CALLS):

    session = generator.create_session()

    protocol_engine.assign_protocol_and_codec(session)

    scenario = choose_scenario()

    print(f"\nScenario Selected : {scenario}")

    print(f"Session {i+1:02d} : {scenario}")

    # Store session
    sessions.append(session)

    handler = SCENARIO_HANDLERS[scenario]

    engine.env.process(

        schedule_call(

            engine.env,

            session,

            logger,

            handler

        )

    )

#--- RUN THE SIMULATION ---
print("\nRunning Simulation...\n")
engine.run()
print("Simulation Finished.\n")

#--- Validate & Store Sessions ---

for session in sessions:
    dependency_engine.validate(session)
    repository.add(session)

#--- Export Datset ---

if repository.count() > 0:
    repository.export_csv()
    stats = Statistics(repository.get_all())
    stats.print_summary()
else:
    print("No sessions to export.")

#--- Save Event Log ---
logger.save_csv()

#logger.print_events()

# ============================================================
# FINAL SUMMARY
# ============================================================

print("\n==============================================")
print("Simulation Completed Successfully")
print("==============================================")

print(f"Users               : {NUMBER_OF_USERS}")
print(f"Sessions Generated  : {repository.count()}")

print("\nGenerated Files:")

print("output/communication_sessions.csv")
print("output/event_log.csv")

print("\n==============================================")