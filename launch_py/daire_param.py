#!/usr/bin/env python3
"""Parametreli dairesel hareket yayinlayan ROS 2 Turtlesim dugumu."""

from geometry_msgs.msg import Twist
from rcl_interfaces.msg import SetParametersResult
import rclpy
from rclpy.node import Node


class DaireParamNode(Node):
    """Kaplumbagayi verilen hiz ve acisal hiz parametreleriyle daire cizdirir."""

    def __init__(self):
        super().__init__('daire_param')

        self.declare_parameter('hiz', 2.0)
        self.declare_parameter('acisal_hiz', 1.0)
        self.declare_parameter('frekans', 10.0)

        self.hiz = float(self.get_parameter('hiz').value)
        self.acisal_hiz = float(self.get_parameter('acisal_hiz').value)
        self.frekans = float(self.get_parameter('frekans').value)
        if self.frekans <= 0.0:
            self.get_logger().warn(
                f'Gecersiz frekans ({self.frekans}), varsayilan 10.0 Hz kullaniliyor.'
            )
            self.frekans = 10.0

        # Goreli topic adi: namespace (kt1 / kt2) otomatik olarak one eklenir
        self.cmd_vel_pub = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.timer = self.create_timer(1.0 / self.frekans, self.timer_callback)
        self.add_on_set_parameters_callback(self.parameter_callback)

        self.get_logger().info(
            f'[{self.get_namespace()}] daire_param baslatildi -> '
            f'hiz={self.hiz:.2f}, acisal_hiz={self.acisal_hiz:.2f}, '
            f'frekans={self.frekans:.1f} Hz'
        )

    def parameter_callback(self, params):
        """Calisma sirasinda parametre degisikliklerini gunceller."""
        for param in params:
            if param.name == 'hiz':
                self.hiz = float(param.value)
            elif param.name == 'acisal_hiz':
                self.acisal_hiz = float(param.value)
            elif param.name == 'frekans':
                if float(param.value) <= 0.0:
                    return SetParametersResult(
                        successful=False,
                        reason='frekans 0 dan buyuk olmalidir',
                    )
                self.frekans = float(param.value)
        self.get_logger().info(
            f'[{self.get_namespace()}] Parametreler guncellendi -> '
            f'hiz={self.hiz:.2f}, acisal_hiz={self.acisal_hiz:.2f}'
        )
        return SetParametersResult(successful=True)

    def timer_callback(self):
        """Kaplumbagaya dairesel hareket icin Twist mesaji yayinlar."""
        cmd = Twist()
        cmd.linear.x = self.hiz
        cmd.angular.z = self.acisal_hiz
        self.cmd_vel_pub.publish(cmd)

    def stop(self):
        """Kapanirken kaplumbagayi durdurur."""
        self.cmd_vel_pub.publish(Twist())


def main(args=None):
    rclpy.init(args=args)
    node = DaireParamNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.stop()
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
