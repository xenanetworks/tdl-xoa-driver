"""Port Commands - Layer 1"""
from __future__ import annotations
from dataclasses import dataclass
import typing
import functools
from xoa_driver.internals.core.builders import (
    build_get_request,
    build_set_request
)
from xoa_driver.internals.core import interfaces
from xoa_driver.internals.core.token import Token
from xoa_driver.internals.core.transporter.registry import register_command
from xoa_driver.internals.core.transporter.protocol.payload import (
    field,
    RequestBodyStruct,
    ResponseBodyStruct,
    XmpByte,
    XmpInt,
    XmpSequence,
    XmpStr,
    Hex,
    XmpHex,
    XmpLong,
)
from .enums import (
    LinkTrainFrameLock,
    LinkTrainCmdResults,
    LinkTrainCmd,
    Layer1ConfigType,
    OnOff,
    FreyaLinkTrainingMode,
    FreyaAutonegMode,
    AutoNegTecAbility,
    AutoNegFECAbility,
    AutoNegPauseAbility,
    AutoNegMode,
    AutoNegStatus,
    AutoNegTechAbilityHCDStatus,
    FECMode,
    PauseMode,
    FreyaOutOfSyncPreset,
    TimeoutMode,
    LinkTrainingStatusMode,
    LinkTrainingStatus,
    LinkTrainingFailureType,
    Layer1Control,
    Layer1Opcode,
    FreyaPCSVariant,
    AutoNegTecAbilityHCD,
    FecCodewordBitErrorMaskMode,
    StartOrStop,
    FreyaPresetResponse,
    FreyaPresetIndex,
    FreyaTapIndex,
    FreyaLinkTrainingRangeResponse,
    ErrorStatus,
    PcsErrorInjectionType,
    ClearStatsDirection,
    PcsLaneErrorInjectionType,
    PhyReachMode,
    PmaMuxMode,
)


@register_command
@dataclass
class PL1_AUTONEGINFO:
    """
    Get advanced auto-negotiation statistics. Statistics are split into a number of pages.
    """

    code: typing.ClassVar[int] = 385
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _page_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        rx_link_codeword_count: int = field(XmpInt(signed=False))
        """received number of Link Code Words (Base Pages)."""
        rx_next_page_message_count: int = field(XmpInt(signed=False))
        """received number of Next Pages - Message Pages."""
        rx_next_page_unformatted_count: int = field(XmpInt(signed=False))
        """received number of Nex Pages - Unformatted Pages."""
        tx_link_codeword_count: int = field(XmpInt(signed=False))
        """transmitted number of Link Code Words (Base Pages)."""
        tx_next_page_message_count: int = field(XmpInt(signed=False))
        """transmitted number of Next Pages - Message Pages."""
        tx_next_page_unformatted_count: int = field(XmpInt(signed=False))
        """transmitted number of Nex Pages - Unformatted Pages."""
        negotiation_hcd_fail_count: int = field(XmpInt(signed=False))
        """number of negotiation HCD (Highest Common Denominator) failures."""
        negotiation_fec_fail_count: int = field(XmpInt(signed=False))
        """number of negotiation FEC failures."""
        negotiation_loss_of_sync_count: int = field(XmpInt(signed=False))
        """number of negotiation Loss of Sync failures."""
        negotiation_timeout_count: int = field(XmpInt(signed=False))
        """number of negotiation timeouts."""
        negotiation_success_count: int = field(XmpInt(signed=False))
        """number of negotiation successes."""
        duration_us: int = field(XmpInt(signed=False))
        """duration of the auto-negotiation in microseconds, from autoneg is enabled on the port to the negotiation is finished."""

    def get(self) -> Token[GetDataAttr]:
        """Get L1 auto-negotiation information. Information is split into a number of pages.

        :return: L1 auto-negotiation information
        :rtype: PL1_AUTONEGINFO.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._page_xindex]))


@register_command
@dataclass
class PL1_LINKTRAININFO:
    """
    Get L1 link training information. Information is per Serdes and split into a number of pages.
    """

    code: typing.ClassVar[int] = 386
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int
    _page_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        duration_us: int = field(XmpInt(signed=False))
        """duration of the auto-negotiation process in microseconds, from autoneg is enabled on the port to the negotiation is finished."""
        lock_lost_count: int = field(XmpInt(signed=False))
        """number of lost locks on auto-neg."""
        pre1_current_level: int = field(XmpInt(signed=False))
        """c(-1) current level."""
        pre1_rx_increment_req_count: int = field(XmpInt(signed=False))
        """c(-1) received number of increment requests."""
        pre1_rx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(-1) received number of decrement requests."""
        pre1_rx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-1) received number of maximum limits of coefficient and equalization requests reached."""
        pre1_rx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-1) received number of maximum limits of equalization requests reached."""
        pre1_rx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(-1) received number of coefficients not supported."""
        pre1_rx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(-1) received number of coefficients at limit."""
        pre1_tx_increment_req_count: int = field(XmpInt(signed=False))
        """c(-1) transmitted number of increment requests."""
        pre1_tx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(-1) transmitted number of decrement requests."""
        pre1_tx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-1) transmitted number of maximum limits of coefficient and equalization requests reached."""
        pre1_tx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-1) transmitted number of maximum limits of equalization requests reached."""
        pre1_tx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(-1) transmitted number of coefficients not supported."""
        pre1_tx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(-1) transmitted number of coefficients at limit."""
        main_current_level: int = field(XmpInt(signed=False))
        """c(0) current level."""
        main_rx_increment_req_count: int = field(XmpInt(signed=False))
        """c(0) received number of increment requests."""
        main_rx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(0) received number of decrement requests."""
        main_rx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(0) received number of maximum limits of coefficient and equalization requests reached."""
        main_rx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(0) received number of maximum limits of equalization requests reached."""
        main_rx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(0) received number of coefficients not supported."""
        main_rx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(0) received number of coefficients at limit."""
        main_tx_increment_req_count: int = field(XmpInt(signed=False))
        """c(0) transmitted number of increment requests."""
        main_tx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(0) transmitted number of decrement requests."""
        main_tx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(0) transmitted number of maximum limits of coefficient and equalization requests reached."""
        main_tx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(0) transmitted number of maximum limits of equalization requests reached."""
        main_tx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(0) transmitted number of coefficients not supported."""
        main_tx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(0) transmitted number of coefficients at limit."""
        post1_current_level: int = field(XmpInt(signed=False))
        """c(1) current level."""
        post1_rx_increment_req_count: int = field(XmpInt(signed=False))
        """c(1) received number of increment requests."""
        post1_rx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(1) received number of decrement requests."""
        post1_rx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(1) received number of maximum limits of coefficient and equalization requests reached."""
        post1_rx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(1) received number of maximum limits of equalization requests reached."""
        post1_rx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(1) received number of coefficients not supported."""
        post1_rx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(1) received number of coefficients at limit."""
        post1_tx_increment_req_count: int = field(XmpInt(signed=False))
        """c(1) transmitted number of increment requests."""
        post1_tx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(1) transmitted number of decrement requests."""
        post1_tx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(1) transmitted number of maximum limits of coefficient and equalization requests reached."""
        post1_tx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(1) transmitted number of maximum limits of equalization requests reached."""
        post1_tx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(1) transmitted number of coefficients not supported."""
        post1_tx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(1) transmitted number of coefficients at limit."""
        pre2_current_level: int = field(XmpInt(signed=False))
        """c(-2) current level."""
        pre2_rx_increment_req_count: int = field(XmpInt(signed=False))
        """c(-2) received number of increment requests."""
        pre2_rx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(-2) received number of decrement requests."""
        pre2_rx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-2) received number of maximum limits of coefficient and equalization requests reached."""
        pre2_rx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-2) received number of maximum limits of equalization requests reached."""
        pre2_rx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(-2) received number of coefficients not supported."""
        pre2_rx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(-2) received number of coefficients at limit."""
        pre2_tx_increment_req_count: int = field(XmpInt(signed=False))
        """c(-2) transmitted number of increment requests."""
        pre2_tx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(-2) transmitted number of decrement requests."""
        pre2_tx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-2) transmitted number of maximum limits of coefficient and equalization requests reached."""
        pre2_tx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-2) transmitted number of maximum limits of equalization requests reached."""
        pre2_tx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(-2) transmitted number of coefficients not supported."""
        pre2_tx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(-2) transmitted number of coefficients at limit."""
        pre3_current_level: int = field(XmpInt(signed=False))
        """c(-3) current level."""
        pre3_rx_increment_req_count: int = field(XmpInt(signed=False))
        """c(-3) received number of increment requests."""
        pre3_rx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(-3) received number of decrement requests."""
        pre3_rx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-3) received number of maximum limits of coefficient and equalization requests reached."""
        pre3_rx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-3) received number of maximum limits of equalization requests reached."""
        pre3_rx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(-3) received number of coefficients not supported."""
        pre3_rx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(-3) received number of coefficients at limit."""
        pre3_tx_increment_req_count: int = field(XmpInt(signed=False))
        """c(-3) transmitted number of increment requests."""
        pre3_tx_decrement_req_count: int = field(XmpInt(signed=False))
        """c(-3) transmitted number of decrement requests."""
        pre3_tx_coeff_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-3) transmitted number of maximum limits of coefficient and equalization requests reached."""
        pre3_tx_eq_limit_reached_count: int = field(XmpInt(signed=False))
        """c(-3) transmitted number of maximum limits of equalization requests reached."""
        pre3_tx_coeff_not_supported_count: int = field(XmpInt(signed=False))
        """c(-3) transmitted number of coefficients not supported."""
        pre3_tx_coeff_at_limit_count: int = field(XmpInt(signed=False))
        """c(-3) transmitted number of coefficients at limit."""
        prbs_total_bits_high: int = field(XmpInt(signed=False))
        """PRBS total bits (most significant 32-bit)."""
        prbs_total_bits_low: int = field(XmpInt(signed=False))
        """PRBS total bits  (least significant 32-bit)."""
        prbs_total_error_bits_high: int = field(XmpInt(signed=False))
        """PRBS total error bits (most significant 32-bit, only bit 15-0 should be used)."""
        prbs_total_error_bits_low: int = field(XmpInt(signed=False))
        """PRBS total error bits (least significant 32-bit)."""
        frame_lock: LinkTrainFrameLock = field(XmpInt(signed=False))
        """frame lock status of the local end."""
        remote_frame_lock: LinkTrainFrameLock = field(XmpInt(signed=False))
        """frame lock status of the remote end."""
        num_frame_errors: int = field(XmpInt(signed=False))

        num_overruns: int = field(XmpInt(signed=False))

        last_ic_received: int = field(XmpInt(signed=False))

        last_ic_sent: int = field(XmpInt(signed=False))

    def get(self) -> Token[GetDataAttr]:
        """Get L1 link training information. Information is per Serdes and split into a number of pages.

        :return: L1 link training information
        :rtype: PL1_LINKTRAININFO.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._page_xindex]))


@register_command
@dataclass
class PL1_LOG:
    """
    Return a log line of either AN or LT for the given Serdes. The log string line contains the latest 100 lines.
    """

    code: typing.ClassVar[int] = 387
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        log_string: str = field(XmpStr())
        """ANLT log string"""

    def get(self) -> Token[GetDataAttr]:
        """Return a log line of ANLT of all serdes on a port. (latest 100 lines)

        :return: a log line from AN/LT for the given Serdes.
        :rtype: PL1_LOG.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))



@register_command
@dataclass
class PL1_CFG_TMP:
    """
    .. warning::

        Still in beta mode. Subjected to changes

    Configure some L1 parameters.
    """

    code: typing.ClassVar[int] = 388
    pushed: typing.ClassVar[bool] = False

    _connection: "interfaces.IConnection"
    _module: int
    _port: int
    _serdes_xindex: int
    _type: Layer1ConfigType

    class GetDataAttr(ResponseBodyStruct):
        """Data structure of the get response.
        """
        values: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))

    class SetDataAttr(RequestBodyStruct):
        """Data structure of the set action.
        """
        values: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))

    def get(self) -> "Token[GetDataAttr]":
        """Get various L1 parameters

        :return: various L1 parameters
        :rtype: PL1_CFG_TMP.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._type]))

    def set(self, values: typing.List[int]) -> "Token":
        """Get various L1 parameters

        :param values: L1 parameters
        :type values: typing.List[int]
        """
        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._type], values=values))


@register_command
@dataclass
class PL1_LINKTRAIN_CMD:
    """
    .. warning::

        Still in beta mode. Subjected to changes

    Link training RPC. Issue link training commands on a given serdes and poll for status
    """

    code: typing.ClassVar[int] = 389
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        cmd: int = field(XmpByte())

        arg: int = field(XmpByte())

        result: LinkTrainCmdResults = field(XmpByte())

        flags: int = field(XmpByte())

    class SetDataAttr(RequestBodyStruct):
        cmd: LinkTrainCmd = field(XmpByte())

        arg: int = field(XmpByte())

    def get(self) -> Token[GetDataAttr]:
        """Get status of current command

        :return: 4 bytes: command, arg, result, flags
        :rtype: PL1_LINKTRAIN_CMD.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))

    def set(self, cmd: LinkTrainCmd, arg: int) -> Token[None]:
        """Issue a link train command (cmd, arg)

        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex], cmd=cmd, arg=arg))


@register_command
@dataclass
class PL1_LT_PHYTXEQ_RANGE:
    """
    Configure the lower and the upper bound of transmit equalizer (native value) of the serdes, and how the serdes responds to an increment/decrement request when either bound is reached.

    """

    code: typing.ClassVar[int] = 417
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int
    _tap_xindex: FreyaTapIndex

    class GetDataAttr(ResponseBodyStruct):
        response: FreyaLinkTrainingRangeResponse = field(XmpByte())
        """byte, the response when either of the bounds is triggered. Default is AUTO."""
        min: int = field(XmpInt())
        """integer, the lower bound of the tap. When set, the value is ignored when <response> == AUTO."""
        max: int = field(XmpInt())
        """integer, the upper bound of the tap. When set, the value is ignored when <response> == AUTO.)"""

    class SetDataAttr(RequestBodyStruct):
        response: FreyaLinkTrainingRangeResponse = field(XmpByte())
        """byte, the response when either of the bounds is triggered. Default is AUTO."""
        min: int = field(XmpInt())
        """integer, the lower bound of the tap. When set, the value is ignored when <response> == AUTO."""
        max: int = field(XmpInt())
        """integer, the upper bound of the tap. When set, the value is ignored when <response> == AUTO.)"""


    def get(self) -> Token[GetDataAttr]:
        """Get the lower and the upper bound of transmit equalizer (native value) of the serdes, and how the serdes responds to an increment/decrement request when either bound is reached.

        :return: lower and upper bound of transmit equalizer (native value) and response mode
        :rtype: PL1_LT_PHYTXEQ_RANGE.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._tap_xindex]))

    def set(self, response:FreyaLinkTrainingRangeResponse, min: int, max: int) -> Token[None]:
        """Set the lower and the upper bound of transmit equalizer (native value) of the serdes, and how the serdes responds to an increment/decrement request when either bound is reached.

        :param response: byte, the response when either of the bounds is triggered. Default is AUTO.
        :type response: FreyaLinkTrainingRangeResponse
        :param min: integer, the lower bound of the tap. When set, the value is ignored when <response> == AUTO.

            * For <tap_index> == PRE3/PRE/POST, negative, scaled by 1E3.
            * For <tap_index> == MAIN/PRE2, positive, scaled by 1E3.

        :type min: int

        :param max: integer, the upper bound of the tap. When set, the value is ignored when <response> == AUTO.

            * For <tap_index> == PRE3/PRE/POST, negative, scaled by 1E3.
            * For <tap_index> == MAIN/PRE2, positive, scaled by 1E3.

        :type max: int
        """
        return Token(
            self._connection,
            build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._tap_xindex], response=response, min=min, max=max))


@register_command
@dataclass
class PL1_LT_PHYTXEQ_RANGE_COEFF:
    """
    Configure the lower and the upper bound of transmit equalizer (IEEE coefficient value) of the serdes, and how the serdes responds to an increment/decrement request when either bound is reached.

    Whenever <response> == AUTO (the default), min and max will have their default values, which can be read with “get”. Any value that attempt to set the min and max when <response> == AUTO will be ignored by the chassis.

    """

    code: typing.ClassVar[int] = 419
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int
    _tap_xindex: FreyaTapIndex

    class GetDataAttr(ResponseBodyStruct):
        response: FreyaLinkTrainingRangeResponse = field(XmpByte())
        """byte, the response when either of the bounds is triggered. Default is AUTO."""
        min: int = field(XmpInt())
        """
        integer, the lower bound of the tap. When set, the value is ignored when <response> == AUTO.

        * For <tap_index> == PRE3/PRE/POST, negative, scaled by 1E3.
        * For <tap_index> == MAIN/PRE2, positive, scaled by 1E3.

        """
        max: int = field(XmpInt())
        """
        integer, the upper bound of the tap. When set, the value is ignored when <response> == AUTO.

        * For <tap_index> == PRE3/PRE/POST, negative, scaled by 1E3.
        * For <tap_index> == MAIN/PRE2, positive, scaled by 1E3.

        """

    class SetDataAttr(RequestBodyStruct):
        response: FreyaLinkTrainingRangeResponse = field(XmpByte())
        """byte, the response when either of the bounds is triggered. Default is AUTO."""
        min: int = field(XmpInt())
        """
        integer, the lower bound of the tap. When set, the value is ignored when <response> == AUTO.

        * For <tap_index> == PRE3/PRE/POST, negative, scaled by 1E3.
        * For <tap_index> == MAIN/PRE2, positive, scaled by 1E3.

        """
        max: int = field(XmpInt())
        """
        integer, the upper bound of the tap. When set, the value is ignored when <response> == AUTO.

        * For <tap_index> == PRE3/PRE/POST, negative, scaled by 1E3.
        * For <tap_index> == MAIN/PRE2, positive, scaled by 1E3.

        """


    def get(self) -> Token[GetDataAttr]:
        """Get the lower and the upper bound of transmit equalizer (IEEE coefficient value) of the serdes, and how the serdes responds to an increment/decrement request when either bound is reached.

        :return: lower and upper bound of transmit equalizer (IEEE coefficient value) and response mode
        :rtype: PL1_LT_PHYTXEQ_RANGE_COEFF.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._tap_xindex]))

    def set(self, response:FreyaLinkTrainingRangeResponse, min: int, max: int) -> Token[None]:
        """Set the lower and the upper bound of transmit equalizer (IEEE coefficient value) of the serdes, and how the serdes responds to an increment/decrement request when either bound is reached.

        :param response: byte, the response when either of the bounds is triggered. Default is AUTO.
        :type response: FreyaLinkTrainingRangeResponse
        :param min: integer, the lower bound of the tap. When set, the value is ignored when <response> == AUTO.
        :type min: int
        :param max: integer, the upper bound of the tap. When set, the value is ignored when <response> == AUTO.
        :type max: int
        """
        return Token(
            self._connection,
            build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._tap_xindex], response=response, min=min, max=max))

@register_command
@dataclass
class PL1_CTRL:
    """
    The Signal Integrity feature offers the equivalent of an Equivalent Time oscilloscope trace of the RX PAM4 signal (later, also PAM2). The trace is done with the A/D converter in the GTM receiver also doing the data sampling / CDR function, i.e. the trace is taken after the RX equalizer.

    The HW characteristics of the Versal GTM used in Freya are: Trace length = 2000 samples, sample resolution = 7 bits 2's complement, i.e. range = -64..63.

    Using the sampled eye scan feature through CLI involves two steps:

    Trigger the acquisition of a trace (PL1_CTRL)

    Retrieve the trace data (PL1_GET_DATA)

    This command is a generic control function related to Layer 1 / SERDES. For now, only used for signal integrity scan.
    """

    code: typing.ClassVar[int] = 424
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int
    _func_xindex: Layer1Control

    class SetDataAttr(RequestBodyStruct):
        opcode: Layer1Opcode = field(XmpInt())
        """Operation code"""

    def set(self, opcode: Layer1Opcode) -> Token[None]:
        """Set the control command

        :param opcode: operation code
        :type opcode: Layer1Opcode
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._func_xindex], opcode=opcode))

@register_command
@dataclass
class PL1_GET_DATA:
    """
    The Signal Integrity feature offers the equivalent of an Equivalent Time oscilloscope trace of the RX PAM4 signal (later, also PAM2). The trace is done with the A/D converter in the GTM receiver also doing the data sampling / CDR function, i.e. the trace is taken after the RX equalizer.

    The HW characteristics of the Versal GTM used in Freya are: Trace length = 2000 samples, sample resolution = 7 bits 2’s complement, i.e. range = -64..63.

    Using the sampled eye scan feature through CLI involves two steps:

    Trigger the acquisition of a trace (PL1_CTRL)

    Retrieve the trace data (PL1_GET_DATA)

    This command is a generic function to retrieve dynamic data related to Layer 1 / SERDES. For now, only used for signal integrity scan.

    For ``func==0``, sampled eye scan:

    * ``result==0``: No data available.

        "No data available" means that either a scan was never started, an acquisition was started and in progress, or the acquired data has become too old (e.g. older than 500 ms). The acquisition time for a trace is in the very low ms-range. If ``result==0``, ``sweep_no`` and ``age_us`` are dummy (=0), and no additional data are returned.

    * ``result==1``: Data returned. In that case, the rest of the parameters apply:

        ``sweep_no``: per-SERDES trace acquisition counter: 1,2,3… Each trace can be returned multiple times, to different users, within its lifetime. A new trace acquisition is triggered with the PL1_CTRL command.

        ``age_us``: The “age” of the trace data in microseconds, i.e. the time from data acquisition from hardware was completed until the time the command reply data is generated.

        ``value``: The rest of the reply is a set of 16 bit signed 2-complement sample values. With present hardware, the range of each sample is -64..63. In XMP scripting, each sample value is represented as two bytes, msb first.

        With present implementation, 2006 sample values (4012 bytes) are returned.

        The first 6 sample values are so-called “sampled levels”: <p1> <p2> < p3> <m1> <m2> <m3>
    """

    code: typing.ClassVar[int] = 425
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int
    _func_xindex: Layer1Control

    class GetDataAttr(ResponseBodyStruct):
        result: int = field(XmpInt())
        """Data availability."""

        sweep_no: int = field(XmpInt())
        """per-SERDES trace acquisition counter."""

        age_us: int = field(XmpInt())
        """the age of the trace data in microseconds, i.e. the time from data acquisition from hardware was completed until the time the command reply data is generated."""

        value: typing.List[int] = field(XmpSequence(types_chunk=[XmpByte()]))
        """a set of 16 bit signed 2-complement sample values. With present hardware, the range of each sample is -64..63. In CLI scripting, each sample value is represented as two bytes, msb first."""

    def get(self) -> Token[GetDataAttr]:
        """Get SIV sample data.

        :return: SIV sample data
        :rtype: PL1_GET_DATA.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._func_xindex]))


@register_command
@dataclass
class PL1_PRESET_CONFIG:
    """
    Configure the preset values (native values) of a serdes and the response to the received IC request.

    """

    code: typing.ClassVar[int] = 426
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int
    _preset_xindex: FreyaPresetIndex

    class GetDataAttr(ResponseBodyStruct):
        response: FreyaPresetResponse = field(XmpByte())
        """integer, byte, the response to the received IC request. Default = ACCEPT."""
        pre3: int = field(XmpInt())
        """integer, pre3 tap value. Default = 0 (neutral)"""
        pre2: int = field(XmpInt())
        """integer, pre2 tap value. Default = 0 (neutral)"""
        pre: int = field(XmpInt())
        """integer, pre tap value. Default = 0 (neutral)"""
        main: int = field(XmpInt())
        """integer, main tap value."""
        post: int = field(XmpInt())
        """integer, post tap value. Default = 0 (neutral)"""

    class SetDataAttr(RequestBodyStruct):
        response: FreyaPresetResponse = field(XmpByte())
        """integer, byte, the response to the received IC request. Default = ACCEPT."""
        pre3: int = field(XmpInt())
        """integer, pre3 tap value. Default = 0 (neutral)"""
        pre2: int = field(XmpInt())
        """integer, pre2 tap value. Default = 0 (neutral)"""
        pre: int = field(XmpInt())
        """integer, pre tap value. Default = 0 (neutral)"""
        main: int = field(XmpInt())
        """integer, main tap value."""
        post: int = field(XmpInt())
        """integer, post tap value. Default = 0 (neutral)"""


    def get(self) -> Token[GetDataAttr]:
        """Get the preset values (native values) of a serdes and the response to the received IC request."""
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._preset_xindex]))

    def set(self, response:FreyaPresetResponse, pre3:int, pre2: int, pre: int, main: int, post: int) -> Token[None]:
        """Set the preset values (native values) of a serdes and the response to the received IC request."""
        return Token(
            self._connection,
            build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._preset_xindex], response=response, pre3=pre3, pre2=pre2, pre=pre, main=main, post=post))


@register_command
@dataclass
class PL1_PRESET_RESET:
    """
    Reset the preset of the serdes to its default values.

    """

    code: typing.ClassVar[int] = 427
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int
    _preset_xindex: FreyaPresetIndex

    class SetDataAttr(RequestBodyStruct):
        pass


    def set(self) -> Token[None]:
        """Reset the preset of the serdes to its default values.
        """
        return Token(
            self._connection,
            build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._preset_xindex]))

@register_command
@dataclass
class PL1_PRESET_CONFIG_LEVEL:
    """
    Configure the preset values (mV/dB values) of a serdes and the response to the received IC request.

    """

    code: typing.ClassVar[int] = 428
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int
    _preset_xindex: FreyaPresetIndex

    class GetDataAttr(ResponseBodyStruct):
        response: FreyaPresetResponse = field(XmpByte())
        """integer, byte, the response to the received IC request. Default = ACCEPT."""
        pre3: int = field(XmpInt())
        """integer, pre3 tap value in dB/10, ranges from 0 to 71. Default = 0 (neutral)"""
        pre2: int = field(XmpInt())
        """integer, pre2 tap value in dB/10, ranges from 0 to 71. Default = 0 (neutral)"""
        pre: int = field(XmpInt())
        """integer, pre tap value in dB/10, ranges from 0 to 187. Default = 0 (neutral)"""
        main: int = field(XmpInt())
        """integer, main tap value in mV, ranges from 507 to 998."""
        post: int = field(XmpInt())
        """integer, post tap value in dB/10, ranges from 0 to 187 Default = 0 (neutral)"""

    class SetDataAttr(RequestBodyStruct):
        response: FreyaPresetResponse = field(XmpByte())
        """integer, byte, the response to the received IC request. Default = ACCEPT."""
        pre3: int = field(XmpInt())
        """integer, pre3 tap value in dB/10, ranges from 0 to 71. Default = 0 (neutral)"""
        pre2: int = field(XmpInt())
        """integer, pre2 tap value in dB/10, ranges from 0 to 71. Default = 0 (neutral)"""
        pre: int = field(XmpInt())
        """integer, pre tap value in dB/10, ranges from 0 to 187. Default = 0 (neutral)"""
        main: int = field(XmpInt())
        """integer, main tap value in mV, ranges from 507 to 998."""
        post: int = field(XmpInt())
        """integer, post tap value in dB/10, ranges from 0 to 187 Default = 0 (neutral)"""


    def get(self) -> Token[GetDataAttr]:
        """Get the preset values (mV/dB values) of a serdes and the response to the received IC request

        :return: Custom preset values and response
        :rtype: PL1_PRESET_CONFIG_LEVEL.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._preset_xindex]))

    def set(self, response:FreyaPresetResponse, pre3:int, pre2: int, pre: int, main: int, post: int) -> Token[None]:
        """Set the preset values (mV/dB values) of a serdes and the response to the received IC request

        :param response: How to respond to the received IC request.
        :type response: FreyaPresetResponse
        :param pre3: The pre3 tap value in dB/10, ranges from 0 to 71.
        :type pre3: int
        :param pre2: The pre2 tap value in dB/10, ranges from 0 to 71.
        :type pre2: int
        :param pre: The pre tap value in dB/10, ranges from 0 to 187.
        :type pre: int
        :param main: The main tap value in mV, ranges from 507 to 998.
        :type main: int
        :param post: The post tap value in dB/10, ranges from 0 to 187.
        :type post: int
        """
        return Token(
            self._connection,
            build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._preset_xindex], response=response, pre3=pre3, pre2=pre2, pre=pre, main=main, post=post))


@register_command
@dataclass
class PL1_PRESET_CONFIG_COEFF:
    """
    Configure the preset values (IEEE coefficient values) of a serdes and the response to the received IC request.

    """

    code: typing.ClassVar[int] = 429
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int
    _preset_xindex: FreyaPresetIndex

    class GetDataAttr(ResponseBodyStruct):
        response: FreyaPresetResponse = field(XmpByte())
        """integer, byte, the response to the received IC request. Default = ACCEPT."""
        pre3: int = field(XmpInt())
        """integer, pre3 tap value, negative, scaled by 1E3. Default = 0 (neutral)"""
        pre2: int = field(XmpInt())
        """integer, pre2 tap value, positive, scaled by 1E3. Default = 0 (neutral)"""
        pre: int = field(XmpInt())
        """integer, pre tap value, negative, scaled by 1E3. Default = 0 (neutral)"""
        main: int = field(XmpInt())
        """integer, main tap value, positive, scaled by 1E3. Default = 1000"""
        post: int = field(XmpInt())
        """integer, post tap value, negative, scaled by 1E3. Default = 0 (neutral)"""

    class SetDataAttr(RequestBodyStruct):
        response: FreyaPresetResponse = field(XmpByte())
        """integer, byte, the response to the received IC request. Default = ACCEPT."""
        pre3: int = field(XmpInt())
        """integer, pre3 tap value, negative, scaled by 1E3. Default = 0 (neutral)"""
        pre2: int = field(XmpInt())
        """integer, pre2 tap value, positive, scaled by 1E3. Default = 0 (neutral)"""
        pre: int = field(XmpInt())
        """integer, pre tap value, negative, scaled by 1E3. Default = 0 (neutral)"""
        main: int = field(XmpInt())
        """integer, main tap value, positive, scaled by 1E3. Default = 1000"""
        post: int = field(XmpInt())
        """integer, post tap value, negative, scaled by 1E3. Default = 0 (neutral)"""


    def get(self) -> Token[GetDataAttr]:
        """Get the preset values (IEEE coefficient values) of a serdes and the response to the received IC request.

        :return: Custom preset values and response
        :rtype: PL1_PRESET_CONFIG_COEFF.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._preset_xindex]))

    def set(self, response:FreyaPresetResponse, pre3:int, pre2: int, pre: int, main: int, post: int) -> Token[None]:
        """Set the preset values (IEEE coefficient values) of a serdes and the response to the received IC request.

        :param response: How to respond to the received IC request.
        :type response: FreyaPresetResponse
        :param pre3: The pre3 tap value, negative, scaled by 1E3.
        :type pre3: int
        :param pre2: The pre2 tap value, positive, scaled by 1E3.
        :type pre2: int
        :param pre: The pre tap value, negative, scaled by 1E3.
        :type pre: int
        :param main: The main tap value, positive, scaled by 1E3.
        :type main: int
        :param post: The post tap value, negative, scaled by 1E3.
        :type post: int
        """
        return Token(
            self._connection,
            build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex, self._preset_xindex], response=response, pre3=pre3, pre2=pre2, pre=pre, main=main, post=post))


@register_command
@dataclass
class PL1_PHYTXEQ_LEVEL:
    """
    Control and monitor the equalizer settings (mV/dB values) of the on-board PHY in the transmission direction (towards the transceiver cage).

    This command returns a variable number of tap values with module-dependent ordering:

    - **Regular Freya**: Original fixed format [pre3, pre2, pre, main, post]
    - **Loki-4P and H-Freya/Edun**: Variable number in N*pre, main, M*post layout

        ``[pre_n, pre_n-1, ..., pre_1, main, post_1, post_2, ..., post_m]``

    Query port capabilities for ``numtxeqtaps`` and ``numtxeqpretaps`` to determine
    the number of taps and layout.

    .. note::

        ``PL1_PHYTXEQ``, ``PL1_PHYTXEQ_LEVEL``, and ``PL1_PHYTXEQ_COEFF`` facilitate the configuration and retrieval of TX tap values, each offering a unique perspective. Modifications made with any of these parameters will result in updates to the read results across all of them.

    """

    code: typing.ClassVar[int] = 430
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        tap_values: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """list of integers, TX EQ tap values in mV/dB. The number and layout depend on the platform:

        - Regular Freya: [pre3, pre2, pre, main, post] where pre3/pre2 in dB/10 (0-71), pre/post in dB/10 (0-187), main in mV (507-998)
        - Loki-4P and H-Freya/Edun: [pre_n, ..., pre_1, main, post_1, post_2, ..., post_m]
          where N = numtxeqpretaps and M = numtxeqtaps - numtxeqpretaps - 1
        """

    class SetDataAttr(RequestBodyStruct):
        tap_values: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """list of integers, TX EQ tap values in mV/dB. The number and layout depend on the platform:

        - Regular Freya: [pre3, pre2, pre, main, post] where pre3/pre2 in dB/10 (0-71), pre/post in dB/10 (0-187), main in mV (507-998)
        - Loki-4P and H-Freya/Edun: [pre_n, ..., pre_1, main, post_1, post_2, ..., post_m]
          where N = numtxeqpretaps and M = numtxeqtaps - numtxeqpretaps - 1
        """

    def get(self) -> Token[GetDataAttr]:
        """Get the TX equalizer settings (mV/dB values) of the on-board PHY.

        The returned tap values layout depends on the platform. Query P_CAPABILITIES
        for ``numtxeqtaps`` and ``numtxeqpretaps`` to determine the format.

        :return: list of TX EQ tap values in mV/dB
        :rtype: PL1_PHYTXEQ_LEVEL.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))

    def set(self, tap_values: typing.List[int]) -> Token[None]:
        """Set the TX equalizer settings (mV/dB values) of the on-board PHY.

        The tap values layout depends on the platform. Query P_CAPABILITIES
        for ``numtxeqtaps`` and ``numtxeqpretaps`` to determine the required format.

        :param tap_values: list of TX EQ tap values in mV/dB in platform-specific order
        :type tap_values: typing.List[int]
        """

        return Token(
            self._connection,
            build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex], tap_values=tap_values))

@register_command
@dataclass
class PL1_PHYTXEQ_COEFF:
    """
    Control and monitor the equalizer settings (IEEE coefficient values) of the on-board PHY in the transmission direction (towards the transceiver cage).

    This command returns a variable number of tap values with module-dependent ordering:

    - **Regular Freya**: Original fixed format [pre3, pre2, pre, main, post]
    - **Loki-4P and H-Freya/Edun**: Variable number in N*pre, main, M*post layout

        ``[pre_n, pre_n-1, ..., pre_1, main, post_1, post_2, ..., post_m]``

    Use P_CAPABILITIES to query ``numtxeqtaps`` and ``numtxeqpretaps`` to determine
    the number of taps and layout.

    .. note::

        PL1_PHYTXEQ, PL1_PHYTXEQ_LEVEL, and PL1_PHYTXEQ_COEFF facilitate the configuration and retrieval of TX tap values, each offering a unique perspective. Modifications made with any of these parameters will result in updates to the read results across all of them.

    The following rules apply:

        * 0.5 approx. <= main <= 1
        * -0.4 approx <= post <= 0
        * -0.4 approx <= pre <= 0
        * 0 <= pre2 <= 0.25 approx.
        * -0.25 approx <= pre3 <= 0
        * The sum of the absolute value of each coefficients must be <= 1.
        * A sum of 1 corresponds to a TX output voltage swing of 1000 mVpp approximately.

    """

    code: typing.ClassVar[int] = 431
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        tap_values: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """list of integers, TX EQ tap values as IEEE coefficients scaled by 1E3. The number and layout depend on the platform:

        - Regular Freya: [pre3, pre2, pre, main, post] where pre3/pre/post are negative, pre2/main are positive
        - Loki-4P and H-Freya/Edun: [pre_n, ..., pre_1, main, post_1, ..., post_m]
          where N = numtxeqpretaps and M = numtxeqtaps - numtxeqpretaps - 1
        """

    class SetDataAttr(RequestBodyStruct):
        tap_values: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """list of integers, TX EQ tap values as IEEE coefficients scaled by 1E3. The number and layout depend on the platform:

        - Regular Freya: [pre3, pre2, pre, main, post] where pre3/pre/post are negative, pre2/main are positive
        - Loki-4P and H-Freya/Edun: [pre_n, ..., pre_1, main, post_1, ..., post_m]
          where N = numtxeqpretaps and M = numtxeqtaps - numtxeqpretaps - 1
        """

    def get(self) -> Token[GetDataAttr]:
        """Get the TX equalizer settings (IEEE coefficient values) of the on-board PHY.

        The returned tap values layout depends on the platform. Query P_CAPABILITIES
        for ``numtxeqtaps`` and ``numtxeqpretaps`` to determine the format.

        :return: list of TX EQ tap values as IEEE coefficients scaled by 1E3
        :rtype: PL1_PHYTXEQ_COEFF.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))

    def set(self, tap_values: typing.List[int]) -> Token[None]:
        """Set the TX equalizer settings (IEEE coefficient values) of the on-board PHY.

        The tap values layout depends on the platform. Query P_CAPABILITIES
        for ``numtxeqtaps`` and ``numtxeqpretaps`` to determine the required format.

        :param tap_values: list of TX EQ tap values as IEEE coefficients scaled by 1E3 in platform-specific order
        :type tap_values: typing.List[int]
        """

        return Token(
            self._connection,
            build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex], tap_values=tap_values))

@register_command
@dataclass
class PL1_AUTONEG_STATUS:
    """
    Returns received technology abilities, FEC abilities, pause abilities, HCD technology ability, FEC mode result, and pause mode result.
    """

    code: typing.ClassVar[int] = 432
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        mode: AutoNegMode = field(XmpInt())
        """Autoneg mode

        :type mode: AutoNegMode
        """
        autoneg_state: AutoNegStatus = field(XmpInt())
        """Autoneg status

        :type autoneg_state: AutoNegStatus
        """

        received_tech_abilities: Hex = field(XmpHex(size=8))
        """Received technology abilities bitmask from the remote port

        To parse the bitmask, refer to the :class:`AutoNegTecAbility` enum IntFlag.

        :type received_tech_abilities: Hex, 16 characters long.
        """

        received_fec_abilities: Hex = field(XmpHex(size=1))
        """Received FEC capabilities bitmask from the remote port

        To parse the bitmask, refer to the :class:`AutoNegFECAbility` enum IntFlag.

        :type received_fec_abilities: Hex, 2 characters long.
        """

        received_pause_mode: Hex = field(XmpHex(size=1))
        """Received pause capabilities bitmask from the remote port

        To parse the bitmask, refer to the :class:`AutoNegPauseAbility` enum IntFlag.

        :type received_pause_mode: Hex, 2 characters long.
        """

        tech_ability_hcd_status: AutoNegTechAbilityHCDStatus = field(XmpInt())
        """HCD technology ability negotiation status

        :type tech_ability_hcd_status: AutoNegTechAbilityHCDStatus
        """

        tech_ability_hcd_value: AutoNegTecAbilityHCD = field(XmpInt())
        """HCD technology ability negotiation result

        :type tech_ability_hcd_value: AutoNegTecAbilityHCD
        """

        fec_mode_result: FECMode = field(XmpInt())
        """FEC mode negotiation result

        :type fec_mode_result: FECMode
        """

        pause_mode_result: PauseMode = field(XmpInt())
        """Pause mode negotiation result

        :type pause_mode_result: PauseMode
        """

    def get(self) -> Token[GetDataAttr]:
        """Get the autonegotiation status.

        :return: The autonegotiation status
        :rtype: PL1_AUTONEG_STATUS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

@register_command
@dataclass
class PL1_AUTONEG_ABILITIES:
    """
    Return the supported technology abilities, FEC abilities, and pause abilities of the port.
    """

    code: typing.ClassVar[int] = 433
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        tech_abilities_supported: Hex = field(XmpHex(size=8))
        """Supported technology abilities by the port. This returns a value in Hex of the format HHHHHHHH (64 bits). Each bit corresponds to technology ability as defined in :class:`AutoNegTecAbility`. A bit of 1 means the corresponding technology ability is supported by the port.


        :type tech_abilities_supported: Hex, 16 characters long.
        """

        fec_modes_supported: Hex = field(XmpHex(size=1))
        """Supported FEC modes by the port. This returns a value in Hex of the format HH (8 bits). Each bit corresponds to FEC mode as defined in :class:`AutoNegFECAbility`. A bit of 1 means the corresponding FEC mode is supported by the port.

        :type fec_modes_supported: Hex, 2 characters long.
        """

        pause_modes_supported: Hex = field(XmpHex(size=1))
        """Pause abilities supported by the port. This returns a value in Hex of the format HH (8 bits). Each bit corresponds to pause mode as defined in :class:`AutoNegPauseAbility`. A bit of 1 means the corresponding FEC mode is supported by the port.

        :type pause_modes_supported: Hex, 2 characters long.
        """

    def get(self) -> Token[GetDataAttr]:
        """Get the supported technology abilities, FEC abilities, and pause abilities of the port.

        :return: The supported abilities
        :rtype: Token[GetDataAttr]
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

@register_command
@dataclass
class PL1_PCS_VARIANT:
    """
    PCS variant configuration.
    """

    code: typing.ClassVar[int] = 434
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        variant: FreyaPCSVariant = field(XmpByte())
        """PCS variant"""

    class SetDataAttr(RequestBodyStruct):
        variant: FreyaPCSVariant = field(XmpByte())
        """PCS variant"""

    def get(self) -> Token[GetDataAttr]:
        """Get the PCS variant configuration.

        :return: The PCS variant configuration
        :rtype: PL1_PCS_VARIANT.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, variant: FreyaPCSVariant) -> Token[None]:
        """Set the PCS variant configuration.

        :param variant: The PCS variant configuration to set
        :type variant: FreyaPCSVariant
        :return: A token indicating the completion of the set operation
        """
        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, variant=variant))



@register_command
@dataclass
class PL1_CWE_CYCLE:
    """
    Configure the FEC codeword error injection cycle.
    """

    code: typing.ClassVar[int] = 435
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        loop: int = field(XmpInt())
        """Loop count of the FEC codeword error injection cycle. <loop> == 0 means continuous."""
        cycle_len: int = field(XmpInt())
        """The number of FEC codewords in the cycle, must be larger than 0 and an even number."""
        error_len: int = field(XmpInt())
        """The number of consecutive errored FEC codewords in a cycle, must not be larger than cycle_len"""

    class SetDataAttr(RequestBodyStruct):
        loop: int = field(XmpInt())
        """Loop count of the FEC codeword error injection cycle. <loop> == 0 means continuous."""
        cycle_len: int = field(XmpInt())
        """The number of FEC codewords in the cycle, must be larger than 0 and an even number."""
        error_len: int = field(XmpInt())
        """The number of consecutive errored FEC codewords in a cycle, must not be larger than cycle_len"""

    def get(self) -> Token[GetDataAttr]:
        """Get the FEC codeword error injection cycle configuration.

        :return: The FEC codeword error injection cycle configuration
        :rtype: PL1_CWE_CYCLE.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, loop: int, cycle_len: int, error_len: int) -> Token[None]:
        """Set the FEC codeword error injection cycle configuration.

        :param loop: Loop count of the FEC codeword error injection cycle. <loop> == 0 means continuous.
        :type loop: int
        :param cycle_len: The number of FEC codewords in the cycle, must be larger than 0 and an even number.
        :type cycle_len: int
        :param error_len: The number of consecutive errored FEC codewords in a cycle, must not be larger than cycle_len
        :type error_len: int
        """
        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, loop=loop, cycle_len=cycle_len, error_len=error_len))

    set_continuous = functools.partialmethod(set, 0)
    """Set continuous loop
    """


@register_command
@dataclass
class PL1_CWE_ERR_SYM_INDICES:
    """
    Configure the positions of the errored symbols in errored codewords.
    """

    code: typing.ClassVar[int] = 436
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        error_sym_indices: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """the indices of the position of the errored symbols.

            * An empty list means there is no errored symbol in the errored codewords.

            * The indices in the list must not duplicate.

            * The indices in the list do not necessarily need to be sorted.

            * The maximum value of an index must not be larger than what the FEC schema allows, e.g. an index must not be larger than 543 for RS(544, 514).

        """

    class SetDataAttr(RequestBodyStruct):
        error_sym_indices: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """the indices of the position of the errored symbols.

            * An empty list means there is no errored symbol in the errored codewords.

            * The indices in the list must not duplicate.

            * The indices in the list do not necessarily need to be sorted.

            * The maximum value of an index must not be larger than what the FEC schema allows, e.g. an index must not be larger than 543 for RS(544, 514).

        """

    def get(self) -> Token[GetDataAttr]:
        """Get the positions of the errored symbols in errored codewords.

        :return: The positions of the errored symbols in errored codewords
        :rtype: PL1_CWE_ERR_SYM_INDICES.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, error_sym_indices: typing.List[int]) -> Token[None]:
        """Set the positions of the errored symbols in errored codewords.

        :param error_sym_indices: The positions of the errored symbols in errored codewords
        :type error_sym_indices: typing.List[int]
        """
        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, error_sym_indices=error_sym_indices))


@register_command
@dataclass
class PL1_CWE_BIT_ERR_MASK:
    """
    Configure the bit error mask for the errored symbols.
    """

    code: typing.ClassVar[int] = 437
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        mode: FecCodewordBitErrorMaskMode = field(XmpInt())
        """bit error mask mode."""
        bitmask: Hex = field(XmpHex(size=2))
        """bit error mask for the errored symbols, big endian, only 10 bits are effective."""

    class SetDataAttr(RequestBodyStruct):
        mode: FecCodewordBitErrorMaskMode = field(XmpInt())
        """bit error mask mode."""
        bitmask: Hex = field(XmpHex(size=2))
        """bit error mask for the errored symbols, big endian, only 10 bits are effective."""

    def get(self) -> Token[GetDataAttr]:
        """Get the bit error mask configuration.

        :return: The bit error mask mode and bitmask
        :rtype: PL1_CWE_BIT_ERR_MASK.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, mode: FecCodewordBitErrorMaskMode, bitmask: Hex) -> Token[None]:
        """Set the bit error mask configuration.

        :param mode: Bit error mask mode
        :type mode: FecCodewordBitErrorMaskMode
        :param bitmask: Bit error mask for the errored symbols, big endian, only 10 bits are effective
        :type bitmask: Hex
        """
        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, mode=mode, bitmask=bitmask))

    set_all_bits = functools.partialmethod(set, FecCodewordBitErrorMaskMode.STATIC, Hex("03FF"))
    """Set all bits to errored bits in an errored symbol.
    """

    set_no_bits = functools.partialmethod(set, FecCodewordBitErrorMaskMode.STATIC, Hex("0000"))
    """Set no bits to errored bits in an errored symbol.
    """


@register_command
@dataclass
class PL1_CWE_FEC_ENGINE:
    """
    Configure which FEC engines to use.
    """

    code: typing.ClassVar[int] = 438
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        bitmask: Hex = field(XmpHex(size=1))
        """big endian.

            * the highest bit corresponds to FEC engine 4 (0x08)

            * the lowest bit corresponds to FEC engine 1 (0x01)

        """

    class SetDataAttr(RequestBodyStruct):
        bitmask: Hex = field(XmpHex(size=1))
        """big endian.

            * the highest bit corresponds to FEC engine 4 (0x08)

            * the lowest bit corresponds to FEC engine 1 (0x01)

        """

    def get(self) -> Token[GetDataAttr]:
        """Get which FEC engines are used.

        :return: The FEC engines bitmask
        :rtype: PL1_CWE_FEC_ENGINE.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, bitmask: Hex) -> Token[None]:
        """Set which FEC engines to use.

        :param bitmask: FEC engines bitmask
        :type bitmask: Hex
        """
        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, bitmask=bitmask))

    set_all_engines = functools.partialmethod(set, Hex("0F"))
    """Use all FEC engines
    """


@register_command
@dataclass
class PL1_CWE_FEC_STATS:
    """
    FEC error injection statistics.
    """

    code: typing.ClassVar[int] = 439
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        total_cw: int = field(XmpLong())
        """Total codewords transmitted."""
        total_correctable_cw: int = field(XmpLong())
        """Total injected correctable codewords."""
        total_uncorrectable_cw: int = field(XmpLong())
        """Total uncorrectable codewords transmitted."""
        total_error_free_cw: int = field(XmpLong())
        """Total error-free codewords transmitted."""
        total_symbol_error: int = field(XmpLong())
        """Total injected symbol errors."""

    def get(self) -> Token[GetDataAttr]:
        """Get FEC error injection statistics.

        :return: FEC error injection statistics
        :rtype: PL1_CWE_FEC_STATS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))


@register_command
@dataclass
class PL1_AUTONEG_CONFIG:
    """
    Auto-negotiation configuration for Freya
    """

    code: typing.ClassVar[int] = 440
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        tech_abilities: Hex = field(XmpHex(size=8))
        fec_abilities: Hex = field(XmpHex(size=1))
        pause_mode: Hex = field(XmpHex(size=1))

    class SetDataAttr(RequestBodyStruct):
        tech_abilities: Hex = field(XmpHex(size=8))
        fec_abilities: Hex = field(XmpHex(size=1))
        pause_mode: Hex = field(XmpHex(size=1))

    def get(self) -> Token[GetDataAttr]:
        """Get the advertised technology abilities, FEC abilities, and pause abilities of the port.

        :return: The advertised abilities
        :rtype: PL1_AUTONEG_CONFIG.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, tech_abilities: Hex, fec_abilities: Hex, pause_mode: Hex) -> Token[None]:
        """Set the advertised technology abilities, FEC abilities, and pause abilities of the port.

        :param tech_abilities: Advertised technology abilities bitmask
        :type tech_abilities: Hex
        :param fec_abilities: Advertised FEC abilities bitmask
        :type fec_abilities: Hex
        :param pause_mode: Advertised pause mode bitmask
        :type pause_mode: Hex
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, advertised_tech_abilities=tech_abilities, advertised_fec_abilities=fec_abilities, advertised_pause_mode=pause_mode))

@register_command
@dataclass
class PL1_ANLT:
    """
    ANLT action
    """

    code: typing.ClassVar[int] = 441
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        an_mode: FreyaAutonegMode = field(XmpByte())

        lt_mode: FreyaLinkTrainingMode = field(XmpByte())

    class SetDataAttr(RequestBodyStruct):
        an_mode: FreyaAutonegMode = field(XmpByte())

        lt_mode: FreyaLinkTrainingMode = field(XmpByte())

    def get(self) -> Token[GetDataAttr]:

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, an_mode: FreyaAutonegMode, lt_mode: FreyaLinkTrainingMode) -> Token[None]:

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, an_mode=an_mode, lt_mode=lt_mode))

    enable_an_only = functools.partialmethod(set, FreyaAutonegMode.ENABLED, FreyaLinkTrainingMode.DISABLED)
    """Enable Autoneg only.
    """

    enable_lt_auto_only = functools.partialmethod(set, FreyaAutonegMode.DISABLED, FreyaLinkTrainingMode.ENABLED_AUTO)
    """Enable Link Training (auto) only.
    """

    enable_lt_interactive_only = functools.partialmethod(set, FreyaAutonegMode.DISABLED, FreyaLinkTrainingMode.ENABLED_INTERACTIVE)
    """Enable Link Training (interactive) only.
    """

    enable_an_lt_auto = functools.partialmethod(set, FreyaAutonegMode.ENABLED, FreyaLinkTrainingMode.ENABLED_AUTO)
    """Enable Autoneg + Link Training (auto).
    """

    enable_an_lt_interactive = functools.partialmethod(set, FreyaAutonegMode.ENABLED, FreyaLinkTrainingMode.ENABLED_INTERACTIVE)
    """Enable Autoneg + Link Training (interactive).
    """

    disable_anlt = functools.partialmethod(set, FreyaAutonegMode.DISABLED, FreyaLinkTrainingMode.DISABLED)
    """Disable ANLT.
    """

@register_command
@dataclass
class PL1_PHYTXEQ:
    """
    Control and monitor the equalizer settings (native values) of the on-board PHY in the transmission direction (towards the transceiver cage).

    This command returns a variable number of tap values with module-dependent ordering:

    - **Regular Freya**: Original fixed format [pre3, pre2, pre, main, post]
    - **Loki-4P and H-Freya/Edun**: Variable number in N*pre, main, M*post layout
      [pre_n, pre_n-1, ..., pre_1, main, post_1, post_2, ..., post_m]

    Use P_CAPABILITIES to query ``numtxeqtaps`` and ``numtxeqpretaps`` to determine
    the number of taps and layout.

    .. note::

        PL1_PHYTXEQ, PL1_PHYTXEQ_LEVEL, and PL1_PHYTXEQ_COEFF facilitate the configuration and retrieval of TX tap values, each offering a unique perspective. Modifications made with any of these parameters will result in updates to the read results across all of them.

    """

    code: typing.ClassVar[int] = 442
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        tap_values: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """list of integers, TX EQ tap values (native values). The number and layout depend on the platform:

        - Regular Freya: [pre3, pre2, pre, main, post]
        - Loki-4P and H-Freya/Edun: [pre_n, ..., pre_1, main, post_1, ..., post_m]
          where N = numtxeqpretaps and M = numtxeqtaps - numtxeqpretaps - 1
        """

    class SetDataAttr(RequestBodyStruct):
        tap_values: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """list of integers, TX EQ tap values (native values). The number and layout depend on the platform:

        - Regular Freya: [pre3, pre2, pre, main, post]
        - Loki-4P and H-Freya/Edun: [pre_n, ..., pre_1, main, post_1, ..., post_m]
          where N = numtxeqpretaps and M = numtxeqtaps - numtxeqpretaps - 1
        """

    def get(self) -> Token[GetDataAttr]:
        """Get the TX equalizer settings (native values) of the on-board PHY.

        The returned tap values layout depends on the platform. Query P_CAPABILITIES
        for ``numtxeqtaps`` and ``numtxeqpretaps`` to determine the format.

        :return: list of TX EQ tap values (native values)
        :rtype: PL1_PHYTXEQ.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))

    def set(self, tap_values: typing.List[int]) -> Token[None]:
        """Set the TX equalizer settings (native values) of the on-board PHY.

        The tap values layout depends on the platform. Query P_CAPABILITIES
        for ``numtxeqtaps`` and ``numtxeqpretaps`` to determine the required format.

        :param tap_values: list of TX EQ tap values (native values) in platform-specific order
        :type tap_values: typing.List[int]
        """

        return Token(
            self._connection,
            build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex], tap_values=tap_values))

@register_command
@dataclass
class PL1_LINKTRAIN_CONFIG:
    """
    Per-port link training settings
    """

    code: typing.ClassVar[int] = 443
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        oos_preset: FreyaOutOfSyncPreset = field(XmpByte())
        timeout_mode: TimeoutMode = field(XmpByte())

    class SetDataAttr(RequestBodyStruct):
        oos_preset: FreyaOutOfSyncPreset = field(XmpByte())
        timeout_mode: TimeoutMode = field(XmpByte())

    def get(self) -> Token[GetDataAttr]:
        """Get the current per-port link training settings.

        :return: The current per-port link training settings
        :rtype: PL1_LINKTRAIN_CONFIG.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, oos_preset: FreyaOutOfSyncPreset, timeout_mode: TimeoutMode) -> Token[None]:
        """Set the current per-port link training settings.

        :param oos_preset: Out-of-sync preset value
        :type oos_preset: FreyaOutOfSyncPreset
        :param timeout_mode: Timeout mode value
        :type timeout_mode: TimeoutMode
        :return: A token indicating the completion of the set operation
        """
        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, oos_preset=oos_preset, timeout_mode=timeout_mode))

@register_command
@dataclass
class PL1_LINKTRAIN_STATUS:
    """
    Per-lane link training status
    """

    code: typing.ClassVar[int] = 444
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        mode: LinkTrainingStatusMode = field(XmpByte())
        """coded byte, link training mode"""
        status: LinkTrainingStatus = field(XmpByte())
        """coded byte, lane status."""
        failure: LinkTrainingFailureType = field(XmpByte())
        """coded byte, failure type."""

    def get(self) -> Token[GetDataAttr]:
        """Get link training status of a lane of a port.

        :return: link training status of a lane of a port, including mode, lane status, and failure type.
        :rtype: PP_LINKTRAINSTATUS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))

@register_command
@dataclass
class PL1_CWE_CONTROL:
    """
    Control the FEC codeword error injection.
    """

    code: typing.ClassVar[int] = 445
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        action: StartOrStop = field(XmpByte())
        """Control action for FEC codeword error injection"""

    class SetDataAttr(RequestBodyStruct):
        action: StartOrStop = field(XmpByte())
        """Control action for FEC codeword error injection"""

    def get(self) -> Token[GetDataAttr]:
        """Get the current control action for FEC codeword error injection.

        :return: The current control action for FEC codeword error injection
        :rtype: PL1_CWE_CONTROL.GetDataAttr
        """
        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, action: StartOrStop) -> Token[None]:
        """Set the control action for FEC codeword error injection.

        :param action: Control action for FEC codeword error injection
        :type action: StartOrStop
        :return: A token indicating the completion of the set operation
        """
        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, action=action))

    set_start = functools.partialmethod(set, StartOrStop.START)
    """Start FEC codeword error injection.
    """

    set_stop = functools.partialmethod(set, StartOrStop.STOP)
    """Stop FEC codeword error injection.
    """


@register_command
@dataclass
class PL1_CWE_FEC_STATS_CLEAR:
    """
    Clear FEC codeword injection TX stats
    """

    code: typing.ClassVar[int] = 446
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class SetDataAttr(RequestBodyStruct):
        pass

    def set(self) -> Token[None]:
        """Clear FEC codeword injection TX stats
        """
        return Token(self._connection, build_set_request(self, module=self._module, port=self._port))


@register_command
@dataclass
class PL1_PNSWAP_TX:
    """
    Enable/disable P/N polarity swap of the SerDes in the transmission direction
    """

    code: typing.ClassVar[int] = 532
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        on_off: OnOff = field(XmpByte())

    class SetDataAttr(RequestBodyStruct):
        on_off: OnOff = field(XmpByte())

    def get(self) -> Token[GetDataAttr]:
        """Get the P/N polarity swap setting of the SerDes in the transmission direction.

        :return: P/N polarity swap setting of the SerDes in the transmission direction
        :rtype: PL1_PNSWAP_TX.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))

    def set(self, on_off: OnOff) -> Token[None]:
        """Set the P/N polarity swap setting of the SerDes in the transmission direction.

        :param on_off: P/N polarity swap setting of the SerDes in the transmission direction.
        :type on_off: OnOff
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, on_off=on_off, indices=[self._serdes_xindex]))

    set_on = functools.partialmethod(set, OnOff.ON)
    """Set P/N polarity swap of the SerDes in the transmission direction to ON
    """

    set_off = functools.partialmethod(set, OnOff.OFF)
    """Set P/N polarity swap of the SerDes in the transmission direction to OFF
    """


@register_command
@dataclass
class PL1_PNSWAP_RX:
    """
    Enable/disable P/N polarity swap of the SerDes in the receiving direction
    """

    code: typing.ClassVar[int] = 533
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        on_off: OnOff = field(XmpByte())

    class SetDataAttr(RequestBodyStruct):
        on_off: OnOff = field(XmpByte())

    def get(self) -> Token[GetDataAttr]:
        """Get the P/N polarity swap setting of the SerDes in the receiving direction.

        :return: P/N polarity swap setting of the SerDes in the receiving direction
        :rtype: PL1_PNSWAP_RX.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))

    def set(self, on_off: OnOff) -> Token[None]:
        """Set the P/N polarity swap setting of the SerDes in the receiving direction.

        :param on_off: P/N polarity swap setting of the SerDes in the receiving direction.
        :type on_off: OnOff
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, on_off=on_off, indices=[self._serdes_xindex]))

    set_on = functools.partialmethod(set, OnOff.ON)
    """Set P/N polarity swap of the SerDes in the receiving direction to ON
    """

    set_off = functools.partialmethod(set, OnOff.OFF)
    """Set P/N polarity swap of the SerDes in the receiving direction to OFF
    """


@register_command
@dataclass
class PL1_CDRLOL_STATUS:
    """
    Returns the current and the latched CDR Loss of Lock (LOL) status of the specified SerDes lane.

    """

    code: typing.ClassVar[int] = 556
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        current: ErrorStatus = field(XmpByte())
        """Current CDR Loss of Lock (LOL) status. `True` indicates a current LOL condition."""

        latched: ErrorStatus = field(XmpByte())
        """Latched CDR Loss of Lock (LOL) status. `True` indicates a LOL condition has occurred."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current and latched CDR Loss of Lock (LOL) status of the specified SerDes lane.

        :return: Current and latched CDR Loss of Lock (LOL) status of the specified SerDes lane
        :rtype: PL1_CDRLOL_STATUS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))



@register_command
@dataclass
class PL1_LOA_STATUS:
    """
    Returns the current and the latched LOA status of the port.

    """

    code: typing.ClassVar[int] = 557
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        current: ErrorStatus = field(XmpByte())
        """Current LOA status. `True` indicates a current LOA condition."""

        latched: ErrorStatus = field(XmpByte())
        """Latched LOA status. `True` indicates a LOA condition has occurred."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current and latched LOA status of the port.

        :return: Current and latched LOA status of the port
        :rtype: PL1_LOA_STATUS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))



@register_command
@dataclass
class PL1_HIBER_STATUS:
    """
    Returns the current and the latched High BER status of the port.
    """

    code: typing.ClassVar[int] = 558
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):

        current: ErrorStatus = field(XmpByte())
        """Current High BER status. `True` indicates a current High BER condition."""

        latched: ErrorStatus = field(XmpByte())
        """Latched High BER status. `True` indicates a High BER condition has occurred."""

    def get(self) -> Token[GetDataAttr]:
        """Get the current and latched High BER status of the port.

        :return: Current and latched High BER status of the port
        :rtype: PL1_HIBER_STATUS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))




@register_command
@dataclass
class PL1_HISER_STATUS:
    """
    Returns the current and latched High SER status of the port, when High SER Alarm, controlled by ``PL1_HISER_ALARM`` command, is enabled. If High SER Alarm is disabled, both status will be `False`.

    High SER status is set if 5560 RS-FEC symbol errors are detected in a contiguous block of 8192 non-overlapping RS-FEC codewords.

    """

    code: typing.ClassVar[int] = 559
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):

        alarm_state: OnOff = field(XmpByte())
        """Current state of the High SER Alarm of the port. `ON` indicates that High SER Alarm is enabled, `OFF` indicates it is disabled. The same alarm state can also be retrieved using ``PL1_HISER_ALARM``."""

        current: ErrorStatus = field(XmpByte())
        """Current High SER status. `True` indicates a current High SER condition."""

        latched: ErrorStatus = field(XmpByte())
        """Latched High SER status. `True` indicates a High SER condition has occurred."""

    def get(self) -> Token[GetDataAttr]:
        """Get the current and latched High SER status of the port.

        :return: Current and latched High SER status of the port
        :rtype: PL1_HISER_STATUS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))


@register_command
@dataclass
class PL1_HISER_ALARM:
    """
    Controls the High SER Alarm state of the port. When enabled, the port will signal a High SER Alarm if 5560 RS-FEC symbol errors are detected in a contiguous block of 8192 non-overlapping RS-FEC codewords (Use ``PL1_HISER_STATUS`` to retrieve the status). When disabled, the High SER Alarm will not be signaled regardless of the symbol error rate.

    """

    code: typing.ClassVar[int] = 560
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        alarm_state: OnOff = field(XmpByte())
        """Enables or disables the High SER Alarm on the port. `ON` enables the alarm, `OFF` disables it."""

    class SetDataAttr(RequestBodyStruct):
        alarm_state: OnOff = field(XmpByte())
        """Enables or disables the High SER Alarm on the port. `ON` enables the alarm, `OFF` disables it."""


    def get(self) -> Token[GetDataAttr]:
        """Get the High SER Alarm state of the port.

        :return: High SER Alarm state of the port
        :rtype: PL1_HISER_ALARM.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, alarm_state: OnOff) -> Token[None]:
        """Set the High SER Alarm state of the port.

        :param alarm_state: Enables or disables the High SER Alarm on the port. `ON` enables the alarm, `OFF` disables it.
        :type alarm_state: OnOff
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, alarm_state=alarm_state))


    set_off = functools.partialmethod(set, OnOff.OFF)
    """Set the High SER Alarm state of the port to `OFF`, disabling the alarm."""

    set_on = functools.partialmethod(set, OnOff.ON)
    """Set the High SER Alarm state of the port to `ON`, enabling the alarm."""



@register_command
@dataclass
class PL1_DEGSER_STATUS:
    """
    This command retrieves the current and latched Degraded SER status of the port.

    A Degraded SER (Symbol Error Rate) Alarm indicates that the pre-FEC (Forward Error Correction) SER has exceeded a predefined threshold, signaling potential signal degradation.

    """

    code: typing.ClassVar[int] = 561
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        current: ErrorStatus = field(XmpByte())
        """Current Degraded SER status. `True` indicates a current Degraded SER condition."""

        latched: ErrorStatus = field(XmpByte())
        """Latched Degraded SER status. `True` indicates a Degraded SER condition has occurred."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current and latched Degraded SER status of the port.

        :return: Current and latched Degraded SER status of the port
        :rtype: PL1_DEGSER_STATUS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))



@register_command
@dataclass
class PL1_DEGSER_THRESH:
    """
    This command configures the thresholds for the Degraded SER Alarm.

    A Degraded SER (Symbol Error Rate) Alarm indicates that the pre-FEC (Forward Error Correction) SER has exceeded a predefined threshold, signaling potential signal degradation.

    Degraded SER is signaled when more than ``act_thresh`` RS-FEC symbol errors are detected within a contiguous block of ``degrade_interval`` RS-FEC codewords. It is no longer signaled when the error count falls below ``deact_thresh`` within a similar degrade_interval.

    An uncorrectable RS-FEC codeword is counted as 16 erroneous symbols to account for the worst-case scenario of complete codeword failure.

    Threshold changes take effect immediately. The activation threshold must be strictly greater than the deactivation threshold.

    The ``degrade_interval`` parameter must be an even number and a multiple of the number of PCS flows as follows:

        - 100G:      2 flows (1 PCS flow, but must be even)
        - 200G/400G: 2 flows (2 PCS flows)
        - 800G/1.6T: 4 flows (4 PCS flows)

    """

    code: typing.ClassVar[int] = 562
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        act_thresh: int = field(XmpInt(signed=False))
        """Number of RS-FEC symbol errors in the specified ``degrade_interval`` to activate Degraded SER Alarm. Valid range is 1 to 65535. ``act_thresh`` must be strictly greater than ``deact_thresh``"""

        deact_thresh: int = field(XmpInt(signed=False))
        """Number of RS-FEC symbol errors in the specified ``degrade_interval`` to deactivate Degraded SER Alarm. Valid range is 0 to 65534. ``deact_thresh`` must be strictly less than ``act_thresh``."""

        degrade_interval: int = field(XmpInt(signed=False))
        """Number of RS-FEC codewords over which to monitor for symbol errors. Valid range is 2 to 65534. Must be an even number and a multiple of the number of PCS flows."""

    class SetDataAttr(RequestBodyStruct):
        act_thresh: int = field(XmpInt(signed=False))
        """Number of RS-FEC symbol errors in the specified ``degrade_interval`` to activate Degraded SER Alarm. Valid range is 1 to 65535. ``act_thresh`` must be strictly greater than ``deact_thresh``"""

        deact_thresh: int = field(XmpInt(signed=False))
        """Number of RS-FEC symbol errors in the specified ``degrade_interval`` to deactivate Degraded SER Alarm. Valid range is 0 to 65534. ``deact_thresh`` must be strictly less than ``act_thresh``."""

        degrade_interval: int = field(XmpInt(signed=False))
        """Number of RS-FEC codewords over which to monitor for symbol errors. Valid range is 2 to 65534. Must be an even number and a multiple of the number of PCS flows."""


    def get(self) -> Token[GetDataAttr]:
        """Get the thresholds for the Degraded SER Alarm.

        :return: Thresholds for the Degraded SER Alarm
        :rtype: PL1_DEGSER_THRESH.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, act_thresh: int, deact_thresh: int, degrade_interval: int) -> Token[None]:
        """Set the thresholds for the Degraded SER Alarm.

        :param act_thresh: Number of RS-FEC symbol errors in the specified ``degrade_interval`` to activate Degraded SER Alarm.
        :type act_thresh: int
        :param deact_thresh: Number of RS-FEC symbol errors in the specified ``degrade_interval`` to deactivate Degraded SER Alarm.
        :type deact_thresh: int
        :param degrade_interval: Number of RS-FEC codewords over which to monitor for symbol errors.
        :type degrade_interval: int
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, act_thresh=act_thresh, deact_thresh=deact_thresh, degrade_interval=degrade_interval))



@register_command
@dataclass
class PL1_LINKDOWN_STATUS:
    """
    Returns the current and the latched Link Down status of the port.
    """

    code: typing.ClassVar[int] = 563
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        current: ErrorStatus = field(XmpByte())
        """Current Link Down status. `True` indicates a current Link Down condition."""

        latched: ErrorStatus = field(XmpByte())
        """Latched Link Down status. `True` indicates a Link Down condition has occurred."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current and latched Link Down status of the port.

        :return: Current and latched Link Down status of the port
        :rtype: PL1_LINKDOWN_STATUS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))



@register_command
@dataclass
class PL1_RX_CNT:
    """
    Returns the cumulative number of Layer-1 errors since last clearance.
    """

    code: typing.ClassVar[int] = 564
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        loa_count: int = field(XmpLong(signed=False))
        """Number of cumulated Loss of Alignment (LOA) events since the last clearance."""

        itb_count: int = field(XmpLong(signed=False))
        """Number of cumulated Invalid 256b/257b Transcode Blocks since the last clearance."""

        err_cw_count: int = field(XmpLong(signed=False))
        """Number of erroneous 64b/66b codewords since the last clearance."""

        link_down_count: int = field(XmpLong(signed=False))
        """Number of cumulated Link Down events since the last clearance."""


    def get(self) -> Token[GetDataAttr]:
        """Returns the cumulative number of Layer-1 errors since last clearance.

        :return: Cumulative number of Layer-1 errors since last clearance
        :rtype: PL1_RX_CNT.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

@register_command
@dataclass
class PL1_INJECT_ERR:
    """
    Inject an error on the Tx port immediately when called.

    """

    code: typing.ClassVar[int] = 565
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class SetDataAttr(RequestBodyStruct):
        type: PcsErrorInjectionType = field(XmpByte())
        """Type of error to inject."""

    def set(self, type: PcsErrorInjectionType) -> Token[None]:
        """Inject an error on the Tx port immediately when called.

        :param type: Type of error to inject
        :type type: PcsErrorInjectionType
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, type=type))

    inject_hiser = functools.partialmethod(set, PcsErrorInjectionType.HISER)
    """Inject HI-SER error"""

    inject_itb = functools.partialmethod(set, PcsErrorInjectionType.ITB)
    """Inject ITB error"""

    inject_errcwd = functools.partialmethod(set, PcsErrorInjectionType.ERRCWD)
    """Inject ERRCWD error"""



@register_command
@dataclass
class PL1_CLEAR:
    """
    Clear Layer 1 counters in the specified direction(s).

    """

    code: typing.ClassVar[int] = 566
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class SetDataAttr(RequestBodyStruct):
        direction: ClearStatsDirection = field(XmpByte())
        """Direction of counters to clear."""

    def set(self, direction: ClearStatsDirection) -> Token[None]:
        """Clear Layer 1 counters in the specified direction(s).

        :param direction: Direction of counters to clear
        :type direction: ClearStatsDirection
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, direction=direction))

    set_none = functools.partialmethod(set, ClearStatsDirection.NONE)
    """Clear no counters"""

    set_rx = functools.partialmethod(set, ClearStatsDirection.RX)
    """Clear RX counters"""

    set_tx = functools.partialmethod(set, ClearStatsDirection.TX)
    """Clear TX counters"""

    set_all = functools.partialmethod(set, ClearStatsDirection.ALL)
    """Clear all counters"""



@register_command
@dataclass
class PL1_RX_FREQ:
    """
    Return the current, minimum and maximum port Rx frequency in Hz of the specified SerDes.

    """

    code: typing.ClassVar[int] = 553
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        current: int = field(XmpLong(signed=False))
        """Current port Rx frequency in Hz."""

        minimum: int = field(XmpLong(signed=False))
        """Minimum port Rx frequency in Hz."""

        maximum: int = field(XmpLong(signed=False))
        """Maximum port Rx frequency in Hz."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current, minimum and maximum port Rx frequency in Hz of the specified SerDes.

        :return: Current, minimum and maximum port Rx frequency in Hz
        :rtype: PL1_RX_FREQ.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))



@register_command
@dataclass
class PL1_TX_FREQ:
    """
    Return the current, minimum and maximum port Tx frequency in Hz.
    """

    code: typing.ClassVar[int] = 567
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        current: int = field(XmpLong(signed=False))
        """Current port Tx frequency in Hz."""

        minimum: int = field(XmpLong(signed=False))
        """Minimum port Tx frequency in Hz."""

        maximum: int = field(XmpLong(signed=False))
        """Maximum port Tx frequency in Hz."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current, minimum and maximum port Tx frequency in Hz.

        :return: Current, minimum and maximum port Tx frequency in Hz
        :rtype: PL1_TX_FREQ.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))



@register_command
@dataclass
class PL1_RX_DATARATE:
    """
    Return the current, minimum and maximum Rx data rates of the specified SerDes in bits per second (bps).
    """

    code: typing.ClassVar[int] = 568
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        current: int = field(XmpLong(signed=False))
        """Current Rx data rate in bps."""

        minimum: int = field(XmpLong(signed=False))
        """Minimum Rx data rate in bps."""

        maximum: int = field(XmpLong(signed=False))
        """Maximum Rx data rate in bps."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current, minimum and maximum Rx data rates of the specified SerDes.

        :return: Current, minimum and maximum Rx data rates
        :rtype: PL1_RX_DATARATE.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))


@register_command
@dataclass
class PL1_TX_DATARATE:
    """
    Return the current, minimum and maximum Tx data rates of the port in bits per second (bps).
    """

    code: typing.ClassVar[int] = 569
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        current: int = field(XmpLong(signed=False))
        """Current Tx data rate in bps."""

        minimum: int = field(XmpLong(signed=False))
        """Minimum Tx data rate in bps."""

        maximum: int = field(XmpLong(signed=False))
        """Maximum Tx data rate in bps."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current, minimum and maximum Tx data rates of the specified port.

        :return: Current, minimum and maximum Tx data rates
        :rtype: PL1_TX_DATARATE.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))



@register_command
@dataclass
class PL1_RX_PPM:
    """
    Return the current, minimum and maximum Rx PPM of the specified SerDes.
    """

    code: typing.ClassVar[int] = 554
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        current: int = field(XmpInt(signed=True))
        """Current Rx PPM."""

        minimum: int = field(XmpInt(signed=True))
        """Minimum Rx PPM."""

        maximum: int = field(XmpInt(signed=True))
        """Maximum Rx PPM."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current, minimum and maximum Rx PPM of the specified SerDes.

        :return: Current, minimum and maximum Rx PPM
        :rtype: PL1_RX_PPM.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))


@register_command
@dataclass
class PL1_TX_PPM:
    """
    Return the current, minimum and maximum Tx PPM of the port.
    """

    code: typing.ClassVar[int] = 555
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        current: int = field(XmpInt(signed=True))
        """Current Tx PPM."""

        minimum: int = field(XmpInt(signed=True))
        """Minimum Tx PPM."""

        maximum: int = field(XmpInt(signed=True))
        """Maximum Tx PPM."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current, minimum and maximum Tx PPM of the specified port.

        :return: Current, minimum and maximum Tx PPM
        :rtype: PL1_TX_PPM.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))


@register_command
@dataclass
class PL1_INJECT_ERR_CNT:
    """
    Returns the cumulative number of Tx Layer-1 errors since last clearance.
    """

    code: typing.ClassVar[int] = 570
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):

        hi_ser_count: int = field(XmpLong(signed=False))
        """Number of cumulated Tx High SER events since the last clearance."""

        itb_count: int = field(XmpLong(signed=False))
        """Number of cumulated Tx Invalid 256b/257b Transcode Blocks since the last clearance."""

        err_cw_count: int = field(XmpLong(signed=False))
        """Number of erroneous Tx 64b/66b codewords since the last clearance."""


    def get(self) -> Token[GetDataAttr]:
        """Returns the cumulative number of Tx Layer-1 errors since last clearance.

        :return: Cumulative number of Tx Layer-1 errors since last clearance
        :rtype: PL1_INJECT_ERR_CNT.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))



@register_command
@dataclass
class PL1_PCSL_LOA_STATUS:
    """
    Returns the current and the latched LOA status of the specified PCS lane.
    """

    code: typing.ClassVar[int] = 571
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _pcsl_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        current: ErrorStatus = field(XmpByte())
        """Current LOA status. `True` indicates a current LOA condition."""

        latched: ErrorStatus = field(XmpByte())
        """Latched LOA status. `True` indicates a LOA condition has occurred."""


    def get(self) -> Token[GetDataAttr]:
        """Get the current and latched LOA status of the specified PCS lane.

        :return: Current and latched LOA status of the specified PCS lane
        :rtype: PL1_PCSL_LOA_STATUS.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._pcsl_xindex]))



@register_command
@dataclass
class PL1_PCSL_AM_CORR:
    """
    Set the AM corruption parameters on the specified PCS lane.

    Select which nibbles in Alignment Marker (AM) to be corrupted and how many successive corrupted AMs should be sent on a specified PCSL.

    To successfully inject an LOA error on a PCSL, the following conditions must be met:

      * When RS-FEC is enabled, at least 4 nibbles in CM should be errored.
      * When RS-FEC is disabled, a single errored bit in CM is enough to trigger an LOA.

    To trigger an LOA error on the PCSL, am_bad_count should be:

      * At least 4, for 40G (no FEC or FC-FEC), 50G ETC (no FEC or FC-FEC), 50GAUI-2 (RS-FEC KP), 100G (no FEC)
      * At least 5, for 50G ETC (RS-FEC KR), 50G IEEE (RS-FEC KP), 100G (RS-FEC KR, RS-FEC KP, RS-FEC KP-Int), 200G (RS-FEC KP-Int), 400G (RS-FEC KP-Int), 800G (RS-FEC KP-Int), 1.6T (RS-FEC KP-Int)

    """

    code: typing.ClassVar[int] = 572
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _pcsl_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        am_bad_count: int = field(XmpInt(signed=False))
        """The number of successive AMs with the configured CM to be sent on the specified PCSL. Default value = 5."""

        cm_nibble_indices: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """The indices of the nibbles in CM to be corrupted. The valid range of nibble index is from 0 to 11 (6 bytes in total). The index list is allowed to be empty, which means no CM nibble will be corrupted. Duplicated indices are allowed but not recommended. Default value = empty list.
        """

    class SetDataAttr(RequestBodyStruct):
        am_bad_count: int = field(XmpInt(signed=False))
        """The number of successive AMs with the configured CM to be sent on the specified PCSL. Default value = 5."""

        cm_nibble_indices: typing.List[int] = field(XmpSequence(types_chunk=[XmpInt()]))
        """The indices of the nibbles in CM to be corrupted. The valid range of nibble index is from 0 to 11 (6 bytes in total). The index list is allowed to be empty, which means no CM nibble will be corrupted. Duplicated indices are allowed but not recommended. Default value = empty list.
        """


    def get(self) -> Token[GetDataAttr]:
        """Get the current PCSL AM corruption configuration.

        :return: Current PCSL AM corruption configuration
        :rtype: PL1_PCSL_AM_CORR.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._pcsl_xindex]))

    def set(self, am_bad_count: int, cm_nibble_indices: typing.List[int]) -> Token[None]:
        """Set the PCSL AM corruption configuration.

        :param am_bad_count: The number of successive AMs with the configured CM to be sent on the specified PCSL.
        :type am_bad_count: int
        :param cm_nibble_indices: The indices of the nibbles in CM to be corrupted.
        :type cm_nibble_indices: typing.List[int]
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, am_bad_count=am_bad_count, cm_nibble_indices=cm_nibble_indices, indices=[self._pcsl_xindex]))



@register_command
@dataclass
class PL1_PCSL_INJECT_ERR:
    """
    Inject an error on the specified PCSL immediately when called.

    """

    code: typing.ClassVar[int] = 574
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _pcsl_xindex: int

    class SetDataAttr(RequestBodyStruct):
        type: PcsLaneErrorInjectionType = field(XmpByte())
        """Type of error to inject."""

    def set(self, type: PcsLaneErrorInjectionType) -> Token[None]:
        """Inject an error on the specified PCSL immediately when called.

        :param type: Type of error to inject
        :type type: PcsLaneErrorInjectionType
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, indices=[self._pcsl_xindex], type=type))

    inject_am = functools.partialmethod(set, PcsLaneErrorInjectionType.AM)
    """Inject Alignment Marker (AM) error"""



@register_command
@dataclass
class PL1_PCSL_INJECT_ERR_CNT:
    """
    Returns the per-pcsl cumulative number of Tx Layer-1 error events since last clearance.
    """

    code: typing.ClassVar[int] = 575
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _pcsl_xindex: int

    class GetDataAttr(ResponseBodyStruct):

        tx_am_err_count: int = field(XmpLong(signed=False))
        """Number of cumulated Tx Alignment Marker (AM) errors since the last clearance."""


    def get(self) -> Token[GetDataAttr]:
        """Returns the per-pcsl cumulative number of Tx Layer-1 error events since last clearance.

        :return: Per-PCSL cumulative number of Tx Layer-1 errors since last clearance
        :rtype: PL1_PCSL_INJECT_ERR_CNT.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._pcsl_xindex]))


@register_command
@dataclass
class PL1_PHY_REACH:
    """
    Configure and read the PHY reach mode of the port.
    The serdes index is dummy; by hardware limitation all serdes share the same reach mode.

    The reach mode controls whether the PHY operates in Extended Reach (ER) or
    Normal Reach (NR) mode, or determines it automatically.
    """

    code: typing.ClassVar[int] = 576
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int
    _serdes_xindex: int

    class GetDataAttr(ResponseBodyStruct):
        mode: PhyReachMode = field(XmpByte())
        """PHY reach mode."""

    class SetDataAttr(RequestBodyStruct):
        mode: PhyReachMode = field(XmpByte())
        """PHY reach mode."""

    def get(self) -> Token[GetDataAttr]:
        """Get the PHY reach mode of the specified SerDes.

        :return: The PHY reach mode
        :rtype: PL1_PHY_REACH.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex]))

    def set(self, mode: PhyReachMode) -> Token[None]:
        """Set the PHY reach mode of the specified SerDes.

        :param mode: The PHY reach mode to set
        :type mode: PhyReachMode
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, indices=[self._serdes_xindex], mode=mode))

    set_auto = functools.partialmethod(set, PhyReachMode.AUTO)
    """Let the PHY determine the reach mode automatically."""

    set_force_er = functools.partialmethod(set, PhyReachMode.FORCE_ER)
    """Force Extended Reach (ER)."""

    set_force_nr = functools.partialmethod(set, PhyReachMode.FORCE_NR)
    """Force Normal Reach (NR)."""


@register_command
@dataclass
class PL1_PMA_MUX:
    """
    PMA bit/symbol multiplexing
    """

    code: typing.ClassVar[int] = 449
    pushed: typing.ClassVar[bool] = False

    _connection: 'interfaces.IConnection'
    _module: int
    _port: int

    class GetDataAttr(ResponseBodyStruct):
        mode: PmaMuxMode = field(XmpByte())

    class SetDataAttr(RequestBodyStruct):
        mode: PmaMuxMode = field(XmpByte())

    def get(self) -> Token[GetDataAttr]:
        """Get the PMA bit/symbol multiplexing mode.

        :return: PMA bit/symbol multiplexing mode
        :rtype: PL1_PMA_MUX.GetDataAttr
        """

        return Token(self._connection, build_get_request(self, module=self._module, port=self._port))

    def set(self, mode: PmaMuxMode) -> Token[None]:
        """Set the PMA bit/symbol multiplexing mode.

        :param mode: PMA bit/symbol multiplexing mode.
        :type mode: PmaMuxMode
        """

        return Token(self._connection, build_set_request(self, module=self._module, port=self._port, mode=mode))

__all__ = [
    "PL1_ANLT",
    "PL1_AUTONEGINFO",
    "PL1_AUTONEG_ABILITIES",
    "PL1_AUTONEG_CONFIG",
    "PL1_AUTONEG_STATUS",
    "PL1_CFG_TMP",
    "PL1_CTRL",
    "PL1_CWE_BIT_ERR_MASK",
    "PL1_CWE_CONTROL",
    "PL1_CWE_CYCLE",
    "PL1_CWE_ERR_SYM_INDICES",
    "PL1_CWE_FEC_ENGINE",
    "PL1_CWE_FEC_STATS",
    "PL1_CWE_FEC_STATS_CLEAR",
    "PL1_GET_DATA",
    "PL1_LINKTRAININFO",
    "PL1_LINKTRAIN_CMD",
    "PL1_LINKTRAIN_CONFIG",
    "PL1_LINKTRAIN_STATUS",
    "PL1_LOG",
    "PL1_LT_PHYTXEQ_RANGE",
    "PL1_LT_PHYTXEQ_RANGE_COEFF",
    "PL1_PCS_VARIANT",
    "PL1_PHYTXEQ",
    "PL1_PHYTXEQ_COEFF",
    "PL1_PHYTXEQ_LEVEL",
    "PL1_PNSWAP_RX",
    "PL1_PNSWAP_TX",
    "PL1_PRESET_CONFIG",
    "PL1_PRESET_CONFIG_COEFF",
    "PL1_PRESET_CONFIG_LEVEL",
    "PL1_PRESET_RESET",
    "PL1_CDRLOL_STATUS",
    "PL1_LOA_STATUS",
    "PL1_HIBER_STATUS",
    "PL1_HISER_STATUS",
    "PL1_HISER_ALARM",
    "PL1_DEGSER_STATUS",
    "PL1_DEGSER_THRESH",
    "PL1_LINKDOWN_STATUS",
    "PL1_RX_CNT",
    "PL1_INJECT_ERR",
    "PL1_CLEAR",
    "PL1_RX_FREQ",
    "PL1_TX_FREQ",
    "PL1_RX_DATARATE",
    "PL1_TX_DATARATE",
    "PL1_RX_PPM",
    "PL1_TX_PPM",
    "PL1_INJECT_ERR_CNT",
    "PL1_PCSL_LOA_STATUS",
    "PL1_PCSL_AM_CORR",
    "PL1_PCSL_INJECT_ERR",
    "PL1_PCSL_INJECT_ERR_CNT",
    "PL1_PHY_REACH",
    "PL1_PMA_MUX",
]
