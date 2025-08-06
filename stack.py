#stack implimention
# import queue
# stack=queue.LifoQueue()
# stack.put(10)
# stack.put(20)
# stack.put(30)
# stack.put(40)
# stack.get()
# stack.get()
# stack.get()
# stack.get()
# print(stack.get()) #empty

import queue
stack=queue.LifoQueue(3)
stack.put(10)
stack.put(20)
stack.put(30)
print(stack.put(40,timeout=1))#give error because size of queue is 3
stack.