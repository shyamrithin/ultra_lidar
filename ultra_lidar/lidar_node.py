import serial, math, rclpy
from sensor_msgs.msg import LaserScan
from rclpy.node import Node

class UltraLidar(Node):
    def __init__(self):
        super().__init__('ultra_lidar')
        self.ser = serial.Serial('/dev/ttyUSB0',115200)
        self.pub = self.create_publisher(LaserScan,'/scan',10)
        self.ranges = [0]*181
        self.create_timer(0.05,self.publish_scan)

    def publish_scan(self):
        while self.ser.in_waiting:
            a,d = self.ser.readline().decode().strip().split(',')
            a = int(a)
            d = float(d)/100
            if d == 0: d = 4.0
            self.ranges[a] = d

        scan = LaserScan()
        scan.header.frame_id = "laser"
        scan.angle_min = 0.0
        scan.angle_max = math.pi
        scan.angle_increment = math.pi/180
        scan.range_min = 0.05
        scan.range_max = 4.0
        scan.ranges = [float(x) for x in self.ranges]
        self.pub.publish(scan)

def main():
    rclpy.init()
    rclpy.spin(UltraLidar())
