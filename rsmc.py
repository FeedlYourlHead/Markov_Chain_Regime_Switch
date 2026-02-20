import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from datetime import datetime
from collections import deque
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.patches import Rectangle
from ibapi.client import EClient
from ibapi.wrapper import EWrapper
from ibapi.contract import Contract
import warnings

warnings.filterwarnings('ignore', category=UserWarning, module='matplotlib') 

class IBApp(EWrapper, EClient):
    def __init__(self, callback=None):
        EClient.__init__(self, self)
        self.connected = False
        self.last_price = None
        self.bid_price = None
        self.ask_price = None
        self.historical_data = {}
        self.hist_done = threading.Event()

    def error(self, reqId, errorCode, errorString, advancedOrderRejectJson=""):
        if errorCode in [2104, 2106, 2176]:
            return 
        if errorCode == 10167:
            print("Note: Using Delayed Market Data")
            return
        print(f'Error | ReqId: {reqId} | ErrorCode: {errorCode}')
        print(f'Msg: {errorString}')

    def nexValidId(self, orderId):
        self.connected = True
        print('Connected to TWS')

    def historicalData(self, reqId, bar):
        if reqId not in self.historical_data:
            self.historical_data[reqId] =[]
        self.historical_data[reqId].append({'o':bar.open, 'h':bar.high, 'l':bar.low, 'c':bar.close} )

    def historicalDataEnd(self, reqId, start, end):
        self.hist_done.set()

    def tickPrice(self, reqId, tickType, price, attrib):

        if price <= 0:
            return

        if tickType == 4:
            self.last_price = price
            if self.callback:
                self.callback('price', price, datetime.now())

        elif tickType == 1:
            self.bid_price == price

        elif tickType == 2:
            self.ask_price = price






