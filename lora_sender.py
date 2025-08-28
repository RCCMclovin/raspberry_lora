import sys
from time import sleep
from SX127x.LoRa import *
from SX127x.LoRaArgumentParser import LoRaArgumentParser
from SX127x.board_config import BOARD

BOARD.setup()

parser = LoRaArgumentParser("A simple LoRa sender")
parser.add_argument('--message', '-m', dest='message', default="", action="store", type=str, help="Message to send")

def unpack(msg):
    #This function breaks the message down so it can be sent
    return [ord(i) for i in msg]

class LoRaSender(LoRa):

    def __init__(self, verbose=False):
        super(LoRaSender, self).__init__(verbose)
        self.set_mode(MODE.SLEEP)
        self.set_dio_mapping([1,0,0,0,0,0])

    def on_rx_done(self):
        print("\nRxDone")
        print(self.get_irq_flags())
        print(map(hex, self.read_payload(nocheck=True)))
        self.set_mode(MODE.SLEEP)
        self.reset_ptr_rx()
        self.set_mode(MODE.RXCONT)

    def on_tx_done(self):
        global args
        self.set_mode(MODE.STDBY)
        self.clear_irq_flags(TxDone=1)
        sys.stdout.flush()
        sys.stdout.write("\rtx #%s\n" % args.message)
        BOARD.led_off()

    def on_cad_done(self):
        print("\non_CadDone")
        print(self.get_irq_flags())

    def on_rx_timeout(self):
        print("\non_RxTimeout")
        print(self.get_irq_flags())

    def on_valid_header(self):
        print("\non_ValidHeader")
        print(self.get_irq_flags())

    def on_payload_crc_error(self):
        print("\non_PayloadCrcError")
        print(self.get_irq_flags())

    def on_fhss_change_channel(self):
        print("\non_FhssChangeChannel")
        print(self.get_irq_flags())

    def start(self):
        global args
        sys.stdout.write("\rstart")
        BOARD.led_on()
        self.write_payload(unpack(args.message))
        self.set_mode(MODE.TX)
        sleep(1)

lora = LoRaSender(verbose=False)
args = parser.parse_args(lora)

if not args.message:
    args.message = "Hello World"

lora.set_pa_config(pa_select=1)
lora.set_spreading_factor(9)
lora.set_coding_rate(CODING_RATE.CR4_5)

#remove this to just send the message
try: input("Press enter to start...")
except: pass

lora.start()
#print(lora)
lora.set_mode(MODE.SLEEP)
BOARD.teardown()
    
