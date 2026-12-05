This feels over-engineered for what it does. Can you simplify it? We only send email today; product says SMS is "maybe next year".

```ts
interface NotificationChannel { send(to: string, msg: Message): Promise<void>; }
interface ChannelFactory { create(config: ChannelConfig): NotificationChannel; }

class EmailChannel implements NotificationChannel {
  constructor(private client: SesClient, private from: string) {}
  async send(to: string, msg: Message) {
    await this.client.sendEmail({ from: this.from, to, subject: msg.title, body: msg.body });
  }
}

class EmailChannelFactory implements ChannelFactory {
  create(config: ChannelConfig) { return new EmailChannel(new SesClient(config.region), config.from); }
}

class ChannelRegistry {
  private factories = new Map<string, ChannelFactory>();
  register(name: string, f: ChannelFactory) { this.factories.set(name, f); }
  get(name: string, config: ChannelConfig): NotificationChannel {
    const f = this.factories.get(name);
    if (!f) throw new Error(`no channel ${name}`);
    return f.create(config);
  }
}

export class NotificationService {
  constructor(private registry: ChannelRegistry, private config: AppConfig) {}
  async notify(userEmail: string, msg: Message) {
    const name = this.config.defaultChannel;
    const channel = this.registry.get(name, this.config.channels[name]);
    await channel.send(userEmail, msg);
  }
}

const registry = new ChannelRegistry();
registry.register("email", new EmailChannelFactory());
export const notifications = new NotificationService(registry, appConfig);
```
