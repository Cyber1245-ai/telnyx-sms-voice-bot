#!/usr/bin/env python3
"""
CLI interface for telnyx-sms-voice-bot.
Usage:
    python cli.py sms --to +1XXXXXXXXXX --message "Hello!"
    python cli.py call --to +1XXXXXXXXXX --webhook https://yourserver.com/webhook
"""

import click
from bot.sms import send_sms
from bot.voice import make_call


@click.group()
def cli():
    """Telnyx SMS & Voice Bot CLI"""
    pass


@cli.command()
@click.option("--to", required=True, help="Destination phone number in E.164 format")
@click.option("--message", required=True, help="SMS message body")
def sms(to, message):
    """Send an outbound SMS message."""
    click.echo(f"Sending SMS to {to}...")
    result = send_sms(to=to, message=message)
    click.echo(f"Message sent! ID: {result.id}")


@cli.command()
@click.option("--to", required=True, help="Destination phone number in E.164 format")
@click.option(
    "--webhook",
    required=True,
    help="Webhook URL to receive call events",
)
def call(to, webhook):
    """Initiate an outbound voice call."""
    click.echo(f"Calling {to}...")
    result = make_call(to=to, webhook_url=webhook)
    click.echo(f"Call initiated! Control ID: {result.call_control_id}")


if __name__ == "__main__":
    cli()
