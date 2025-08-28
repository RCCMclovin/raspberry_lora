# A simple code for using LORA on Raspberry pi

This repository uses codee from [https://github.com/raspberrypi-tw/lora-sx1276](https://github.com/raspberrypi-tw/lora-sx1276) as a library and the objective is to facilitate the use of this code for the IoTS laboratory in UFAM.

I connected the module this way:

<table>
	<tr>
		<td>LoRa SX1276</td><td>Raspberry Pi 4B</td>
	</tr>
	<tr>
		<td>3.3v</td><td>3.3v</td>
	</tr>
	<tr>
		<td>GND</td><td>GND</td>
	</tr>
	<tr>
		<td>NSS</td><td>GPIO.8</td>
	</tr>
	<tr>
		<td>DIO0</td><td>GPIO.22</td>
	</tr>
	<tr>
		<td>MOSI</td><td>GPIO.10</td>
	</tr>
	<tr>
		<td>MISO</td><td>GPIO.9</td>
	</tr>
	<tr>
		<td>SCK</td><td>GPIO.11</td>
	</tr>
</table>

This repository contains 3 sample codes, sender, receiver and a beacon.