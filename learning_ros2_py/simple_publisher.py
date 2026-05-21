
"""
I am curently creating a minimal level publisher node in ROS2 that sends the hello world self.msg 
to the topic.

topic description: 
/simple_topic_py - std_self.msgs/String

author: Karna Raj Karki 
date: May 11 2026 
 
"""

# importing the required module
import rclpy # this is ros2 client python library
from rclpy.node import Node # importing Class Node from file node.py inside of folder rcply
from std_msgs.msg import String # importing class String, a text message typr  for the message that is going to be published

# creating a blueprint for the publisher node
class PublisherNode(Node):
  def __init__(self):
    super().__init__('publisher_node') # passing the name of the publisher node and initializing the node

  # creating a publisher in here by passing it what kind of data is in the topic, the name of the channel, and the queqe to place in the buffer
    self.publisher_1 = self.create_publisher(String, '/simple_topic_py', 10)
      # publisher object is returned in here like <Publisher object> 
    
    time_period = 1 # 1 second
    self.i = 0 
    # creating a timer for periodically transmitting the message
    self.timer = self.create_timer(time_period, self.timer_callback)

  def timer_callback(self):
    # creating a new string message object 
    self.msg = String()

    # getting the message to publish
    self.msg.data = 'Oi, .......: %d' % self.i

    # publishing the message to topic 
    self.publisher_1.publish(self.msg)
      # here self.publisher is the publisher object and publish is the method of Publish
      
    # self.get_logger is replaced by Logger object and info is the method of Logger Class/Object
    self.get_logger().info("just published: %s" % self.msg.data)

    self.i += 1

def main():
  # initializing the ROS2 communication
  rclpy.init(args = None)

  # making the object of the PublisherNode, creating publisher node in real
  publisher_node = PublisherNode()

  # for publising the node in the endless loop
  rclpy.spin(publisher_node)

  # to destroy the node created when ctrl+c is pressed or terminal is exited / it is optional and autmatically gets destroyed
  publisher_node.destroy_node()

  # shutting down the ROS2 comunication system
  rclpy.shutdown()

if __name__  == "__main__":
  main()
