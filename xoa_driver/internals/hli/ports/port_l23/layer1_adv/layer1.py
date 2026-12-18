from typing import (
    TYPE_CHECKING,
    Tuple,
)

from xoa_driver.internals.commands import (
    PL1_CLEAR,
    PL1_CDRLOL_STATUS,
    PL1_RX_FREQ,
    PL1_TX_FREQ,
    PL1_RX_DATARATE,
    PL1_TX_DATARATE,
    PL1_RX_PPM,
    PL1_TX_PPM,
)


from .pcs import PcsLayerAdv
from .event_logging import L1EventLogging
from .cgmii_capture import L1CGMIICapture
from .pmd import PmdLayerAdv

if TYPE_CHECKING:
    from xoa_driver.internals.core import interfaces as itf
    from ..family_freya import FamilyFreya
    from ..family_edun import FamilyEdun


class SerdesAdv:
    """Serdes Advanced Statistics"""

    def __init__(self, conn: "itf.IConnection", module_id: int, port_id: int, serdes_idx: int) -> None:

        self.rx_cdr_lol = PL1_CDRLOL_STATUS(conn, module_id, port_id, serdes_idx)
        """Returns the current and the latched CDR Loss of Lock (LOL) status of the specified Serdes.

        :type: PL1_CDRLOL_STATUS
        """

        self.rx_freq = PL1_RX_FREQ(conn, module_id, port_id, serdes_idx)
        """Return the current, minimum and maximum port Rx frequency in Hz of the specified SerDes.

        :type: PL1_RX_FREQ
        """

        self.rx_ppm = PL1_RX_PPM(conn, module_id, port_id, serdes_idx)
        """Return the current, minimum and maximum port Rx frequency offset in parts per million (ppm) of the specified SerDes.

        :type: PL1_RX_PPM
        """

        self.rx_datarate = PL1_RX_DATARATE(conn, module_id, port_id, serdes_idx)
        """Return the current, minimum and maximum port Rx datarate in bits per second (bps) of the specified SerDes.

        :type: PL1_RX_DATARATE
        """
        
        self.pmd = PmdLayerAdv(conn, module_id, port_id, serdes_idx)
        """PMD configuration and status

        :type: PmdLayerAdv
        """


class Layer1Adv:
    def __init__(self, conn: "itf.IConnection", port: "FamilyFreya | FamilyEdun") -> None:
        module_id, port_id = port.identity

        self.serdes: Tuple["SerdesAdv", ...] = tuple(
            SerdesAdv(conn, module_id, port_id, serdes_idx=idx)
            for idx in range(port.info.capabilities.serdes_count)
        )
        """SerDes Lane

        :type: Tuple[SerdesAdv, ...]
        """

        self.tx_freq = PL1_TX_FREQ(conn, module_id, port_id)
        """Return the current, minimum and maximum port Tx frequency in Hz.

        :type: PL1_TX_FREQ
        """

        self.tx_ppm = PL1_TX_PPM(conn, module_id, port_id)
        """Return the current, minimum and maximum port Tx frequency offset in parts per million (ppm).

        :type: PL1_TX_PPM
        """

        self.tx_datarate = PL1_TX_DATARATE(conn, module_id, port_id)
        """Return the current, minimum and maximum port Tx datarate in bits per second (bps).

        :type: PL1_TX_DATARATE
        """

        self.pcs = PcsLayerAdv(conn, port)
        """PCS configuration and status

        :type: PcsLayerAdv
        """

        self.clear = PL1_CLEAR(conn, module_id, port_id)
        """Clear Layer 1 advanced statistics counters on the port.

        :type: PL1_CLEAR
        """

        self.event_logging = L1EventLogging(conn, module_id, port_id)
        """Event logging subscription configuration and status.

        :type: L1EventLogging
        """

        self.cgmii_capture = L1CGMIICapture(conn, module_id, port_id)
        """Layer-1 CGMII Capture interface for the actual CGMII capture.

        :type: L1CGMIICapture
        """
