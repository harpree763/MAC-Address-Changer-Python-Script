import subprocess
import optparse
import re
def getfunction(): 
    parser=optparse.OptionParser()
    parser.add_option("-i","--interface",dest="interface",help="network name")
    parser.add_option("-m","--mac",dest="new_mac",help="NEW mac address")
    (options,arguments)=parser.parse_args()
    if not options.interface:
        parser.error("[!] please fill interface or check --help")
    elif not options.new_mac:
        parser.error("[!] please provide new mac address or check --help")
    else:
        return options

def firstfunction(interface,new_mac):
    subprocess.call(["ifconfig", interface, "down"])
    subprocess.call(["ifconfig", interface, "hw", "ether", new_mac])
    subprocess.call(["ifconfig", interface, "up"])
optios= getfunction()
firstfunction(optios.interface,optios.new_mac)
all_data=subprocess.check_output(["ifconfig",optios.interface])
data_in_str=str(all_data)
if optios.new_mac in data_in_str:
    print("[*]MAC changed to ",optios.new_mac)
else:
    print("[!]  FAILED TO CHANGE MAC")

