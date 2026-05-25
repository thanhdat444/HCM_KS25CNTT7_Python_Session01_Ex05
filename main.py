print('=========Phiếu Khai Báo=======');
name_patient = input('Hãy nhập tên :');

patient_id = input('Hãy nhập mã bệnh nhân:');

body_temperature = float(input('Nhiệt độ của bệnh nhân: '));

heart_rate = int(input('Nhịp tim của bệnh nhân:'));

print('=======Phiếu khám điện tử========')
print('Họ và tên:',name_patient);
print('Mã bệnh nhân:',patient_id);
print('Nhiệt độ của bệnh nhân:',body_temperature,'độ c');
print('Nhịp tim của bệnh nhân:',heart_rate,'nhịp/phút');