#!usr/bin/env python3

"""
simple testing suite for publisher made in python

Subscription node: subscriber_node
Publisher node: publisher_node
Publishing topic: /simple_topic_py - std_msgs/String (publishes hello world i msg with incresed i counter)

author: Brishkamal Karki
date: May 21
"""
import rclpy
from std_msgs.msg import String
import pytest # is test is not sucessfull raises the assertsion error
from learning_ros2_py.simple_subscriber import SubscriberNode

def test_node_creation():
  """
  This func tests:
   I. whether the subscriber node with given name is created or not, 
   II. whether the subscriber with the given name is present or not
   III. whether the  topic is in inexistance or not 
  """

  # initialising ros2 communication system
  rclpy.init()
  try:
    node = SubscriberNode() 
 
    assert node.get_name() == "subscriber_node"   
    assert hasattr(node, "subscriber_1")    
    assert node.subscriber_1.topic_name == "/simple_topic_py"   
  finally:    
    rclpy.shutdown()   
    
if __name__ ==  "__main__": 
  pytest.main(['-v']) 

