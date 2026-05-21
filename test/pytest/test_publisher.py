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
from learning_ros2_py.simple_publisher import PublisherNode

def test_node_creation():
  """
  This func tests:
   I. whether the publisher node with given name is created or not, 
   II. whether the publisher with the given name is present or not
   III. whether the  topic is in inexistance or not 
  """

  # initialising ros2 communication system
  rclpy.init()
  try:
    node = PublisherNode()

    assert node.get_name == "publisher_node"
    assert hasattr(node, "publisher_1")
    assert node.publisher_1.topic_name == "/simple_topic_py"
  finally:
    rclpy.shutdown()

def test_message_counter():
  """
  This func tests whether the counter of the message 'hello world' is increasin by 1 or not in each timer callback
  """

  rclpy.init()
  try:
    node = PublisherNode()

    initial_counter = node.i  
    node.timer_callback()
    assert node.i == initial_counter + 1
  finally:
    rclpy.shutdown()
  
def test_message_content():
  """
  This func tests whether the message content is correctly written or not.
  """

  rclpy.init()
  try:
    node = PublisherNode()

    initial_counter = node.i
    msg = String()
    msg.data = f"Oi, .......: {initial_counter}"
    node.timer_callback()
    assert node.msg == "Oi, ........: 1"
  
  finally:
    rclpy.shutdown()

if __name__ ==  "__main__":
  pytest.main(['-v'])