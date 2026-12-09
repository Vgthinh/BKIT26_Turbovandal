#include <stdio.h>
#include <stdint.h>
#include <stdbool.h>
typedef enum {
    BRAKE = 0,
    STOP  = 1
} StopMode;
typedef enum {
    CM     = 0,
    DEGREE = 1
} UnitType;
typedef enum {
    M1 = 1, M2 = 2, E1 = 3, E2 = 4, M3 = 5, M4 = 6
} MotorPort;
typedef enum {
    S1 = 1, S2 = 2, S3 = 3, S4 = 4
}
ServoPort;
/* Khai báo nguyên mẫu hàm điều khiển phần cứng */
void delay_ms(uint32_t ms);
bool button_is_pressed(uint8_t pin);
void button_deinit(uint8_t pin);

void mdv2_init(void);
void motor_run(MotorPort port, int speed);
void motor_set_encoder(MotorPort port, int rpm, int ppr, int gears);

void servo_set_limit(ServoPort port, int min_angle, int max_angle);
void servo_run_angle(ServoPort port, int angle, int speed);
void servo_spin(ServoPort port, int speed);

void drivebase_init_4wd(MotorPort m1, MotorPort m2, MotorPort m3, MotorPort m4);
void drivebase_use_gyro(bool enable);
void drivebase_set_speed(int speed, int min_speed);
void drivebase_forward_for(float value, UnitType unit, StopMode then);
void drivebase_backward_for(float value, UnitType unit, StopMode then);
void drivebase_turn_left_for(float value, UnitType unit, StopMode then);
void drivebase_turn_right_for(float value, UnitType unit, StopMode then);
void drivebase_stop(void);

void neopix_show_hex(uint8_t index, uint32_t hex_color);

/* =========================================================
 * LOGIC CHÍNH CỦA ROBOT
 * ========================================================= */

void on_abutton_D3_pressed(void) {
    /* --- GIAI ĐOẠN 1: CUỘN / THU BÓNG --- */
    drivebase_set_speed(40, 40);
    drivebase_backward_for(13, CM, BRAKE);

    motor_run(M3, 50); // motor5: Rulo cuộn bóng
    for (int count = 0; count < 4; count++) {
        drivebase_backward_for(4, CM, BRAKE);
    }

    drivebase_forward_for(5, CM, BRAKE);
    drivebase_turn_right_for(90, DEGREE, STOP);
    drivebase_backward_for(12, CM, BRAKE);

    for (int count2 = 0; count2 < 4; count2++) {
        drivebase_backward_for(4, CM, BRAKE);
    }
    delay_ms(3000);

    /* --- GIAI ĐOẠN 2: CẤP BÓNG VÀ BẮN BÓNG --- */
    drivebase_forward_for(15, CM, BRAKE);
    drivebase_turn_left_for(91, DEGREE, STOP);
    drivebase_backward_for(5, CM, BRAKE);

    motor_run(M4, 100); // motor6: Bánh đà bắn bóng
    delay_ms(1000);

    for (int count3 = 0; count3 < 10; count3++) {
        servo_spin(S3, 60); // servo3: Đẩy bóng
        delay_ms(600);
        servo_spin(S3, 0);
        delay_ms(400);
    }

    servo_spin(S3, 0);
    motor_run(M4, 0);
    neopix_show_hex(0, 0x00FF00);

    /* --- GIAI ĐOẠN 3: DI CHUYỂN SÂN VÀ GẠT CƠ CẤU --- */
    drivebase_forward_for(10, CM, BRAKE);
    drivebase_turn_right_for(90, DEGREE, STOP);
    drivebase_forward_for(55, CM, BRAKE);
    delay_ms(500);
    drivebase_turn_right_for(91, DEGREE, STOP);

    servo_run_angle(S2, 90, 90); // servo2
    delay_ms(500);
    drivebase_backward_for(30, CM, BRAKE);
    drivebase_forward_for(60, CM, BRAKE);
    servo_run_angle(S2, 0, 90);

    drivebase_turn_left_for(180, DEGREE, STOP);
    drivebase_forward_for(45, CM, BRAKE);
    drivebase_turn_left_for(90, DEGREE, STOP);
    drivebase_forward_for(107, CM, BRAKE);
    drivebase_turn_left_for(90, DEGREE, STOP);
    drivebase_forward_for(10, CM, BRAKE);

    servo_run_angle(S1, 91, 90); // servo1
    delay_ms(1000);
    drivebase_backward_for(30, CM, BRAKE);
    drivebase_forward_for(60, CM, BRAKE);
}
void deinit(void) {
    button_deinit(D3_PIN);
    drivebase_stop();
    motor_run(M3, 0);
    motor_run(M4, 0);
    servo_spin(S3, 0);
}
void setup(void) {
    printf("App started\n");

    mdv2_init();
    drivebase_init_4wd(M1, M2, E1, E2);

    motor_set_encoder(E1, 350, 11, 34); // motor3
    motor_set_encoder(E2, 350, 11, 34); // motor4

    servo_set_limit(S1, 0, 180);
    servo_run_angle(S1, 0, 90);

    servo_set_limit(S2, 0, 180);
    servo_run_angle(S2, 0, 90);

    servo_set_limit(S4, 0, 180);
    servo_run_angle(S4, 0, 90);

    drivebase_use_gyro(false);
    drivebase_set_speed(70, 40);
}
int main(void) {
    setup();

    while (1) {
        if (button_is_pressed(D3_PIN)) {
            delay_ms(50); // Chống dội phím
            if (button_is_pressed(D3_PIN)) {
                on_abutton_D3_pressed();
                while (button_is_pressed(D3_PIN)) {
                    delay_ms(10);
                }
            }
        }
        delay_ms(100);
    }

    deinit();
    return 0;
}
