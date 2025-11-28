#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rospy
from geometry_msgs.msg import Twist
from std_msgs.msg import Float64


class CmdVelToWheels:
    def __init__(self):

        # Robot geometry
        self.L = 0.15      # half-length (meters)
        self.H = 0.10      # half-width  (meters)
        self.Rw = 0.076    # wheel radius (meters)

        # Publishers
        self.w1_pub = rospy.Publisher('/test_base/wheel1_velocity_controller/command', Float64, queue_size=10)
        self.w2_pub = rospy.Publisher('/test_base/wheel2_velocity_controller/command', Float64, queue_size=10)
        self.w3_pub = rospy.Publisher('/test_base/wheel3_velocity_controller/command', Float64, queue_size=10)
        self.w4_pub = rospy.Publisher('/test_base/wheel4_velocity_controller/command', Float64, queue_size=10)

        # Subscribe to cmd_vel
        rospy.Subscriber('/cmd_vel', Twist, self.callback)

        rospy.loginfo("cmdvel_to_wheels.py started correctly.")

    def callback(self, msg):

        # Body-frame velocities
        vx = msg.linear.x
        vy = -msg.linear.y
        wz = msg.angular.z

        LpH = self.L + self.H

        # Inverse kinematics for omni wheel
        w1 = (-vx - vy - LpH * wz) / self.Rw
        w2 = ( vx - vy + LpH * wz) / self.Rw
        w3 = ( vx + vy - LpH * wz) / self.Rw
        w4 = (-vx + vy + LpH * wz) / self.Rw

        # Publish wheel speeds
        self.w1_pub.publish(w1)
        self.w2_pub.publish(-w2)
        self.w3_pub.publish(w3)
        self.w4_pub.publish(-w4)


if __name__ == '__main__':
    rospy.init_node('cmdvel_to_wheels')
    CmdVelToWheels()
    rospy.spin()

