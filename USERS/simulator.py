import heapq
import random
import numpy as np
from collections import deque

ARRIVAL = 1
DEPARTURE = 2
THINK_DONE = 3
TIMEOUT = 4

# Event class to represent events in the simulation
class Event:

    # constructor to initialize the event with time, type, and associated request
    def __init__(self, time, etype, request=None):
        self.time = time
        self.etype = etype
        self.request = request

    # comparison method to allow events to be sorted by time in the event list
    def __lt__(self, other):
        return self.time < other.time


# Request class to represent user requests in the simulation
class Request:

    # constructor to initialize the request with user ID, arrival time, service time, and timeout
    def __init__(self, uid, arrival, service, timeout):
        self.uid = uid
        self.arrival = arrival
        self.service = service
        self.remaining = service
        self.timeout = timeout
        self.server = None
        self.last_core = None
        self.timed_out = False
        self.completed = False

# Server class to represent CPU cores in the simulation
class Server:

    # constructor to initialize the server with an ID and set it to idle
    def __init__(self, sid):
        self.sid = sid
        self.busy = False
        self.req = None
        self.last_start = 0
        self.busy_time = 0

# QueueSystem class to manage the servers and request queues in the simulation
class QueueSystem:

    # Constructor to initialize the queue system with a given number of cores and maximum threads, and set up the server list and queues
    def __init__(self, cores, max_threads):

        self.servers = [Server(i) for i in range(cores)]
        self.thread_queue = deque()
        self.core_queue = deque()
        self.max_threads = max_threads
        self.active_threads = 0

    # Method to find an idle Server
    def idle_server(self):
        for s in self.servers:
            if not s.busy:
                return s
        return None

    # add a request to the thread queue
    def enqueue_thread(self, r):
        self.thread_queue.append(r)

    # remove and return next request from thread queue
    def dequeue_thread(self):
        if self.thread_queue:
            return self.thread_queue.popleft()
        return None
    
    # add a request to the core queue
    def enqueue_core(self, r):
        self.core_queue.append(r)

    # remove and return next request from core queue
    def dequeue_core(self):
        if self.core_queue:
            return self.core_queue.popleft()
        return None
    
    def dequeue_core_affinity(self, core_id):
        for r in self.core_queue:
            if r.last_core == core_id:
                self.core_queue.remove(r)
                return r
        return self.dequeue_core()

# simulator class to run the discrete evvent simulaton
class Simulator:

    # constructor to initialize simulator with parameter
    def __init__(self,
                 users=50,
                 cores=4,
                 max_threads=50,
                 service_dist="exp",
                 quantum=0.01,
                 context=.001,
                 sim_time=2000,
                 warmup=200):

        self.users = users
        self.cores = cores
        self.trace = False

        self.service_dist = service_dist

        self.quantum = quantum
        self.context = context
        self.sim_time = sim_time
        self.warmup = warmup

        self.system = QueueSystem(cores, max_threads)

        self.time = 0
        self.event_list = []

        self.metrics = {
            "resp": [],
            "good": 0,
            "bad": 0,
            "timeouts": 0,
            "completed": 0
        }

        self.last_event = 0
        self.area_q = 0
        self.area_busy = 0

    # exponential distribution generator for service times
    def expon(self, mean):
        return -mean * np.log(random.random())
    
    # think time genetaor with mean 0f 6sec and std of 3 sec, discard non neg think time
    def think(self):
        return max(0,random.normalvariate(6,3))

    # service time generator based on the specified distribution type (exponential, constant, or uniform)
    def service(self):

        if self.service_dist == "exp":

            # exponential distribution with mean of 0.045 sec, shifted by 0.045 sec to avoid short service times
            return np.random.exponential(0.045/2)+0.045/2

        elif self.service_dist == "const":

            # const service time of 0.045 sec
            return 0.045

        elif self.service_dist == "uniform":

            # uniform distribution between 0.03 and 0.06 sec mean of 0.045 sec
            return random.uniform(.03, .06)

        else:
            raise ValueError("Unknown service distribution")
        
    # time out of min .5 sec + distribution of mean 2 std 1
    def timeout(self):
        return max(0.1,random.normalvariate(2,1)+.5)
    
    # schedule an event by adding it to the event list (priority queue)
    def schedule(self, ev):
        heapq.heappush(self.event_list, ev)

    def initialize(self):

        for u in range(self.users):
            
            t = self.think()

            # initial request for each user with UID, arrival time 0, service time 0, and timeout 0 
            r = Request(u, 0, 0, 0)

            self.schedule(Event(t, THINK_DONE, r))

    # advance simulation time to the next event and return that event
    def timing(self):

        ev = heapq.heappop(self.event_list)

        self.time = ev.time

        return ev
    
    # update stats for queue length utilization 
    def update_stats(self):

        if self.time<self.warmup:
            self.last_event=self.time
            return

        dt = self.time - self.last_event

        self.last_event = self.time

        self.area_q += len(self.system.thread_queue) * dt

        busy = sum([1 for s in self.system.servers if s.busy])

        if self.last_event >= self.warmup:
            self.area_busy += busy * dt

    # think done event handler to create a new request and schedule its arrival and timeout events
    def think_done(self, ev):
        if self.trace:
            print(f"[{self.time:.4f}] THINK_DONE user={ev.request.uid}")

        uid = ev.request.uid

        service = self.service()

        timeout = self.timeout()

        r = Request(uid, self.time, service, timeout)

        self.schedule(Event(self.time, ARRIVAL, r))

        self.schedule(Event(self.time + timeout, TIMEOUT, r))

    # arrival event handler to process incoming requests, assign them to servers or queues as needed
    def arrival(self, ev):
        
        r = ev.request
        if self.trace:
            print(f"[{self.time:.4f}] ARRIVAL req={r.uid}")

        # thread available to handle the request
        if self.system.active_threads < self.system.max_threads:
            self.system.active_threads += 1


            s = self.system.idle_server()
            # server available to handle the request immediately
            if s:

                self.start_service(s, r)
            # server not available, enqueue the request in the core queue
            else:

                self.system.enqueue_core(r)

        # thread limit reached, enqueue the request in the thread queue
        else:

            self.system.enqueue_thread(r)
            if self.trace:
                print(f"[{self.time:.4f}] THREAD_WAIT req={r.uid}")

    # start service for a request on a given server
    def start_service(self, s, r):

        s.busy = True
        s.req = r
        r.server = s
        r.last_core=s.sid
        s.last_start = self.time

        run = min(self.quantum, r.remaining)

        r.remaining -= run

        if r.remaining >0:
            delay=run+self.context
        else:
            delay=run

        if self.trace:
            print(f"[{self.time:.4f}] START core={s.sid} req={r.uid} remaining={r.remaining:.4f}")

        self.schedule(Event(self.time + delay, DEPARTURE, r))

    # departure event handler to process completed requests, update metrics, and schedule next events
    def departure(self, ev):

        r = ev.request
        s = r.server

        if r.remaining > 0:

            self.system.enqueue_core(r)

            next_r = self.system.dequeue_core_affinity(s.sid)

            if next_r:

                self.start_service(s, next_r)
            else:
                s.busy = False

            if self.trace:
                print(f"[{self.time:.4f}] PREEMPT core={s.sid} req={r.uid} remaining={r.remaining:.4f}")

        else:

            s.busy = False

            r.completed = True

            s.busy_time += self.time - s.last_start

            self.system.active_threads -= 1

            if self.time > self.warmup:

                rt = self.time - r.arrival

                self.metrics["resp"].append(rt)

                self.metrics["completed"] += 1

                if r.timed_out:
                    self.metrics["bad"] += 1
                else:
                    self.metrics["good"] += 1

            think = self.think()

            self.schedule(Event(self.time + think,
                                THINK_DONE, r))

            next_core_req=self.system.dequeue_core_affinity(s.sid)

            if next_core_req:
                self.start_service(s,next_core_req)

            else:
                next_r = self.system.dequeue_thread()
                if next_r:
                    self.system.active_threads += 1
                    self.start_service(s, next_r)
            #  if next_r:

            #      self.system.active_threads += 1
            #      idle = self.system.idle_server()
            #      if idle:
            #          self.start_service(idle, next_r)
            #      else:
            #          self.system.enqueue_core(next_r)


        if self.trace:
            print(f"[{self.time:.4f}] COMPLETE req={r.uid} RT={self.time - r.arrival:.4f} timeout={r.timed_out}")

    # timeout event handler to mark requests as timed out 
    def timeout_event(self, ev):

        r = ev.request

        # already completed request, ignore timeout
        if r.completed:
            return
        
        # not completed, mark as timed out and update metrics
        if not r.timed_out:

            r.timed_out = True

            if self.time > self.warmup:
                self.metrics["timeouts"] += 1

        if self.trace:
            print(f"[{self.time:.4f}] TIMEOUT req={r.uid}")

    # main simulation loop to process events until simulation time is reached
    def run(self):

        self.initialize()

        while self.event_list and self.time < self.sim_time:

            ev = self.timing()

            self.update_stats()

            if ev.etype == THINK_DONE:
                self.think_done(ev)

            elif ev.etype == ARRIVAL:
                self.arrival(ev)

            elif ev.etype == DEPARTURE:
                self.departure(ev)

            elif ev.etype == TIMEOUT:
                self.timeout_event(ev)

        return self.report()
    
    # generate a report of the collected metrics after the simulation is complete
    def report(self):

        if not self.metrics["resp"]:
            return None

        rt = np.mean(self.metrics["resp"])

        dur = self.sim_time - self.warmup

        throughput = self.metrics["completed"] / dur
        goodput = self.metrics["good"] / dur
        badput = self.metrics["bad"] / dur
        drop = self.metrics["timeouts"] / (self.metrics["completed"] + self.metrics["timeouts"] + 1e-9)

        dur = self.time-self.warmup
        util = self.area_busy / (self.cores * dur)

        return {
            "response_time": rt,
            "throughput": throughput,
            "goodput": goodput,
            "badput": badput,
            "drop_rate": drop,
            "utilization": util
        }