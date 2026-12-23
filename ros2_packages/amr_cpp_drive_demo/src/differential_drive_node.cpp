#include <memory>
#include <functional>

#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/twist.hpp"
#include "std_msgs/msg/float64_multi_array.hpp"

class DifferentialDriveNode : public rclcpp::Node
{
public:
    DifferentialDriveNode()
    : Node("differential_drive_node")
    {
        wheel_radius_ = 0.10;
        wheel_separation_ = 0.54;

        velocity_subscriber_ =
            this->create_subscription<geometry_msgs::msg::Twist>(
                "/amr_cpp_drive_demo/cmd_vel",
                10,
                std::bind(
                    &DifferentialDriveNode::velocity_callback,
                    this,
                    std::placeholders::_1
                )
            );

        wheel_publisher_ =
            this->create_publisher<std_msgs::msg::Float64MultiArray>(
                "/amr_cpp_drive_demo/wheel_angular_velocities",
                10
            );

        RCLCPP_INFO(
            this->get_logger(),
            "AMR C++ Differential Drive Calculator started."
        );
    }

private:
    void velocity_callback(
        const geometry_msgs::msg::Twist::SharedPtr msg)
    {
        const double linear_velocity = msg->linear.x;
        const double angular_velocity = msg->angular.z;

        const double left_wheel_velocity =
            (linear_velocity -
             (angular_velocity * wheel_separation_ / 2.0))
            / wheel_radius_;

        const double right_wheel_velocity =
            (linear_velocity +
             (angular_velocity * wheel_separation_ / 2.0))
            / wheel_radius_;

        std_msgs::msg::Float64MultiArray output;

        output.data = {
            left_wheel_velocity,
            right_wheel_velocity
        };

        wheel_publisher_->publish(output);

        RCLCPP_INFO(
            this->get_logger(),
            "Left wheel: %.3f rad/s | Right wheel: %.3f rad/s",
            left_wheel_velocity,
            right_wheel_velocity
        );
    }

    double wheel_radius_;
    double wheel_separation_;

    rclcpp::Subscription<geometry_msgs::msg::Twist>::SharedPtr
        velocity_subscriber_;

    rclcpp::Publisher<std_msgs::msg::Float64MultiArray>::SharedPtr
        wheel_publisher_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);

    rclcpp::spin(
        std::make_shared<DifferentialDriveNode>()
    );

    rclcpp::shutdown();

    return 0;
}
