import inspect
import logging

class loggerClass:

    @staticmethod
    def getLogger():
        loggerName = inspect.stack()[1][3]
        logger = logging.getLogger(loggerName)
        logfile =logging.FileHandler("D:\\pro\\OrangeHRM\\Logs\\OrangeHRM.log")
        logformat = logging.Formatter("%(asctime)s : %(levelname)s : %(name)s : %(funcName)s : %(lineno)s -->  %(message)s")
        logfile.setFormatter(logformat)

        logger.addHandler(logfile)
        logger.setLevel(logging.INFO)

        return logger

