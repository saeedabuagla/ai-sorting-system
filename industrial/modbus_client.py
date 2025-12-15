from pymodbus.client import ModbusTcpClient, ModbusSerialClient
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ModbusController:
    def __init__(self, connection_type='tcp', **kwargs):
        """
        Initialize Modbus Controller.
        :param connection_type: 'tcp' or 'rtu' (serial)
        :param kwargs: arguments for the client (host, port, port name, baudrate, etc.)
        """
        self.connection_type = connection_type
        self.kwargs = kwargs
        self.client = None
        self.connected = False

    def connect(self):
        """Establish connection to the PLC."""
        try:
            if self.connection_type == 'tcp':
                # Default host='localhost', port=502 if not provided
                host = self.kwargs.get('host', '127.0.0.1')
                port = self.kwargs.get('port', 502)
                self.client = ModbusTcpClient(host, port=port)
            elif self.connection_type == 'rtu':
                # Serial defaults
                port = self.kwargs.get('port', 'COM1')
                baudrate = self.kwargs.get('baudrate', 9600)
                self.client = ModbusSerialClient(
                    method='rtu', 
                    port=port, 
                    baudrate=baudrate,
                    stopbits=self.kwargs.get('stopbits', 1),
                    bytesize=self.kwargs.get('bytesize', 8),
                    parity=self.kwargs.get('parity', 'N')
                )
            else:
                logger.error(f"Unknown connection type: {self.connection_type}")
                return False

            self.connected = self.client.connect()
            if self.connected:
                logger.info(f"Connected to Modbus {self.connection_type} server.")
            else:
                logger.warning("Failed to connect to Modbus server.")
            
            return self.connected
        except Exception as e:
            logger.error(f"Exception during connection: {e}")
            self.connected = False
            return False

    def disconnect(self):
        """Close connection."""
        if self.client:
            self.client.close()
            self.connected = False
            logger.info("Disconnected from Modbus.")

    def write_coil(self, address, value):
        """Write a single coil."""
        if not self.connected:
            logger.warning("Not connected. Cannot write.")
            return False
            
        try:
            result = self.client.write_coil(address, value)
            if result.isError():
                logger.error(f"Error writing coil {address}: {result}")
                return False
            return True
        except Exception as e:
            logger.error(f"Exception writing coil: {e}")
            return False

    def read_holding_registers(self, address, count=1):
        """Read holding registers."""
        if not self.connected:
            logger.warning("Not connected. Cannot read.")
            return None
            
        try:
            result = self.client.read_holding_registers(address, count)
            if result.isError():
                logger.error(f"Error reading registers {address}: {result}")
                return None
            return result.registers
        except Exception as e:
            logger.error(f"Exception reading registers: {e}")
            return None
