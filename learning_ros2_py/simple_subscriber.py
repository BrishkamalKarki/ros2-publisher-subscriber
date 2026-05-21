
"""
This is a subscriber node that subscribe to hello world message from topic.

topic descrpition:
/simple_topic_py - std_msgs/String

author: Karna Raj Karki
date: May 12 2026
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SubscriberNode(Node):
  def __init__(self):
    super().__init__('subscriber_node')
    self.subscriber_1 = self.create_subscription(
      String, '/simple_topic_py', self.listener_callback, 10
    )
 
  def listener_callback(self, msg):
    self.get_logger().info("just published: %s" % msg.data)

def main():
  rclpy.init() 
  subscriber_node = SubscriberNode() 
  rclpy.spin(subscriber_node)
  subscriber_node.destroy_node()
  rclpy.shutdown()

if __name__ == '__main__':
  main()

