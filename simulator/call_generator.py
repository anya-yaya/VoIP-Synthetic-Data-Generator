''' user001 calls user005 '''

import uuid
import random

from models.session import Session


class CallGenerator:

    def __init__(self, users):

        self.users = users

    def create_session(self):

        caller = random.choice(self.users)

        callee = random.choice(self.users)

        while caller.user_id == callee.user_id:

            callee = random.choice(self.users)

        session = Session(

            session_id=str(uuid.uuid4())[:8],

            caller_id=caller.user_id,

            callee_id=callee.user_id,

            caller_ip=caller.ip_address,

            callee_ip=callee.ip_address

        )

        return session