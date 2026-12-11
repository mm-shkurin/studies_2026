# Обзор студенческих репозиториев ООАиП / OOAD

## mm-shkurin/ooaip_space_ship2026 — issues (задания ЛР2)

### #1 [ISSUE] [closed] 2.1 Добавление gitignore

1. Настроить .gitignore
Критерии приемки:
В репозитории нет файлов, которые генерируются автоматически в процессе сборки.

---

### #2 [PR] [closed] 2.1 Добавление gitignore

1. Настроить .gitignore
Критерии приемки:
В репозитории нет файлов, которые генерируются автоматически в процессе сборки.
Close #1

---

### #3 [ISSUE] [closed] 2.2 Добавление ci pipline

2. Настроить github CI pipeline, который:
собирает проект,
выполняет все тесты,
вычисляет коэффициент покрытия кода тестами,
публикует в комментариях отчет о покрытии.
Критерий приемки:
Pipeline срабатывает только на PR.
Pipeline оптимально расходует минуты, например, не производит компиляцию проекта повторно при выполнении тестирования.
Важно! Коэффициент покрытия кода тестами любого PR должен быть больше 90%.

---

### #4 [PR] [closed] 2.2 Добавление ci pipline

2. Настроить github CI pipeline, который:
собирает проект,
выполняет все тесты,
вычисляет коэффициент покрытия кода тестами,
публикует в комментариях отчет о покрытии.
Критерий приемки:
Pipeline срабатывает только на PR.
Pipeline оптимально расходует минуты, например, не производит компиляцию проекта повторно при выполнении тестирования.
Важно! Коэффициент покрытия кода тестами любого PR должен быть больше 90%.

Close #3

---

### #5 [ISSUE] [closed] 2.3 Добавление интерфейса ICommand

3. Определить интерфейс для команд.
Критерии приемки:
Определен базовый интерфейс ICommand для всех команд, удовлетворящий SOLID.

---

### #6 [ISSUE] [open] 2.4 Добавление вектора в n-мерном пространастве

4. Вектор в n-мерном пространстве.
Для представления скорости, положения объекта в пространстве реализовать класс Vector, который является моделью вектора n-мерного пространства с целочисленными координатами. Для векторов должна быть реализована операция сложения.

Критерии приемки:

Класс реализует вектор пространства любой размерности.
Реализован тест, который проверяет, что при сложении веткоров (1, -1, 2) и (-1, 1, -2) получается вектор (0,0,0).
Реализован тест, который проверяет, что при сложении векторов (1, 2, 3) И (1, 2) выбрасывается исключение ArgumentException.
Реализован тест, который проверяет, что при сложении векторов (1, 2) И (1, 2, 3) выбрасывается исключение ArgumentException.
Реализован тест, который проверят, что два покоординатно совпадающих вектора, но разных объекта, равны между собой при сравнении через метод Equals.
Реализован тест, который проверят, что два покоординатно совпадающих вектора, но разных объекта, равны между собой при сравнении через метод ==.
Реализован тест, который проверят, что два покоординатно несовпадающих вектора, неравны между собой при сравнении через метод Equals.
Реализован тест, который проверят, что два покоординатно несовпадающих вектора, неравны между собой при сравнении через метод !=.
Реализован тест, который проверяет наличие хэш-кода у вектора.

---

### #7 [ISSUE] [open] 2.5 Добавление команды Move для равномерного поступательного движения без деформации

Команда MoveCommand выполняет равномерное поступательное движение объекта без деформации за один дискретный момент времени.

Критерии приемки:

Реализован тест, который проверяет, что если движущийся объект находится в точке пространства с координатами (12,5) и имеет мгновенную скорость (-4, 1), то в следующий дискретный момент времени он окажется в точке пространства с координатами (8, 6).
Реализован тест, который проверяет, что если невозможно определить местонахождение движущегося объекта в пространстве, то команда Move выбрасывает исключение.
Реализован тест, который проверяет, что если у движущегося объекта невозможно определить скорость, то команда Move выбрасывает исключение.
Реализован тест, который проверяет, что если у движущегося объекта невозможно изменить местонахождение, то команда Move выбрасывает исключение.

---

### #8 [ISSUE] [open] 2.6 Добавление  регистрации зависимости Commands.Move в IoC

Зарегистрировать зависимость "Commands.Move" в IoC, с помощью которой можно разрешить команду MoveCommand по игровому объекту. Для регистрации зависимости определить отдельную команду с префиксом RegisterIoCDependency
Критерии приемки:

Реализован тест, который проверяет, что при выполнении Execute класса RegisterIoCDependencyMoveCommand зависимость разрешается.

---

### #9 [ISSUE] [open] 2.7 Добавление угла н плоскости

Для представления угла наклона к оси OX игрового объекта реализовать класс Angle. Внутри Angle представлен как рациональное число, причем знаменатель у всех углов будет одинаковый (его можно сделать статическим полем). Для угла должна быть реализована операция сложения и должна быть возможность вычисления синуса и косинуса от Angle без предварительного явного приведения к типу Double: Math.Cos(angle).

Критерии приемки:

Реализован тест, который проверяет, что при сложении углов (5, 8) и (7, 8) получается вектор (4,8).
Реализован тест, который проверят, что два угла (15, 8) и (23, 8), равны между собой при сравнении через метод Equals.
Реализован тест, который проверят, что два угла (15, 8) и (23, 8), равны между собой при сравнении через метод ==.
Реализован тест, который проверят, что углы (1,8) и (2, 8) неравны между собой при сравнении через метод Equals.
Реализован тест, который проверят, что углы (1,8) и (2, 8) неравны между собой при сравнении через метод !=.
Реализован тест, который проверяет наличие хэш-кода у угла.

---

### #10 [PR] [closed] 2.3 Добавление интерфейса ICommand

3. Определить интерфейс для команд.
Критерии приемки:
Определен базовый интерфейс ICommand для всех команд, удовлетворящий SOLID.
Close #5

---

## mm-shkurin/space_ooaip — issues

### #1 [ISSUE] [closed] 2.1. Настроить .gitignore

**Критерии приемки:**
В репозитории нет файлов, которые генерируются автоматически в процессе сборки.

---

### #2 [PR] [closed] Lab2 gitignore

close #1

---

### #3 [ISSUE] [closed] 2.2. Настроить github CI pipeline

- собирает проект,
- выполняет все тесты,
- вычисляет коэффициент покрытия кода тестами,
- публикует в комментариях отчет о покрытии.

**Критерий приемки:**
1. Pipeline срабатывает только на PR.
2. Pipeline оптимально расходует минуты, например, не производит компиляцию проекта повторно при выполнении тестирования.

**Важно!** Коэффициент покрытия кода тестами любого PR должен быть больше 90%.

---

### #4 [PR] [closed] Lab 2.2. CI pipeline

Close #3

---

### #5 [ISSUE] [open] 2.3. Определить интерфейс для команд.

**Критерии приемки:**
Определен базовый интерфейс ICommand для всех команд, удовлетворящий SOLID.

---

### #6 [PR] [open] 2.3. Command interface

close #5

---

### #7 [ISSUE] [open] 2.4. Вектор в n-мерном пространстве.

Для представления скорости, положения объекта в пространстве реализовать класс Vector, который является моделью вектора n-мерного пространства с целочисленными координатами. Для векторов должна быть реализована операция сложения.

**Критерии приемки:**

- Класс реализует вектор пространства любой размерности.
- Реализован тест, который проверяет, что при сложении веткоров (1, -1, 2) и (-1, 1, -2) получается вектор (0,0,0).
- Реализован тест, который проверяет, что при сложении векторов (1, 2, 3) И (1, 2) выбрасывается исключение ArgumentException.
- Реализован тест, который проверяет, что при сложении векторов (1, 2) И (1, 2, 3) выбрасывается исключение ArgumentException.
- Реализован тест, который проверят, что два покоординатно совпадающих вектора, но разных объекта, равны между собой при сравнении - через метод Equals.
- Реализован тест, который проверят, что два покоординатно совпадающих вектора, но разных объекта, равны между собой при сравнении через метод ==.
- Реализован тест, который проверят, что два покоординатно несовпадающих вектора, неравны между собой при сравнении через метод Equals.
- Реализован тест, который проверят, что два покоординатно несовпадающих вектора, неравны между собой при сравнении через метод !=.
- Реализован тест, который проверяет наличие хэш-кода у вектора.

---

### #8 [PR] [closed] 2.4. Vector class

Close #7

---

### #9 [PR] [open] 2.4. Vector Class

close #7

---

## Ветки brndmgd/OOAnD (самый полный прогресс)

- `fix/ci`
- `lab2/01_gitignore`
- `lab2/02_pipline`
- `lab2/03_icommand`
- `lab2/04_vector`
- `lab2/05_movecommand`
- `lab02/06_moveioc`
- `lab2/07_angle`
- `lab2/08_rotatecommand`
- `lab2/09_rotateioc`
- `lab2/10_macrocommand`
- `lab2/11_ioc_macrocommand`
- `lab2/12_macrocommand_strategy`
- `lab2/13_ioc_macro_moverotate`
- `lab2/14_sendcommand`
- `lab2/15_register_ioc_ependency_send_command`
- `lab2/16_icommandinjectable`
- `lab2/17_commandinjectablecommand`
- `lab2/18_register_dependency_command_injectable_command`
- `lab2/19_action_start`
- `lab3/authorization`
- `lab3/01_game_object_repository`
- `lab3/02_authorization`
- `lab3/03_torpedo`
- `lab3/04_shoot_command`
- `lab3/05_game_class`
- `lab4/collision`
- `main`

## Дерево файлов `brndmgd/OOAnD@lab2/19_action_start`

- `.github/workflows/ci.yml`
- `.gitignore`
- `Common/core.dll`
- `Common/scopes.dll`
- `Game/Commands/CommandInjectableCommand.cs`
- `Game/Commands/MacroCommand.cs`
- `Game/Commands/RotateCommand.cs`
- `Game/Commands/SendCommand.cs`
- `Game/Commands/StartCommand.cs`
- `Game/Game.csproj`
- `Game/Interfaces/ICommandInjectable.cs`
- `Game/Interfaces/ICommandReceiver.cs`
- `Game/Interfaces/IRotatable.cs`
- `Game/IoC/RegisterIoCDependencyActionsStart.cs`
- `Game/IoC/RegisterIoCDependencyCommandInjectableCommand.cs`
- `Game/IoC/RegisterIoCDependencyMacroCommand.cs`
- `Game/IoC/RegisterIoCDependencyRotateCommand.cs`
- `Game/IoC/RegisterIoCDependencySendCommand.cs`
- `Game/Models/Angle.cs`
- `Game/Models/Vector.cs`
- `OOAnD.sln`
- `README.md`
- `Tests/AngleTests.cs`
- `Tests/CommandInjectableCommandTests.cs`
- `Tests/CommandInjectableIoCTests.cs`
- `Tests/MacroCommandTests.cs`
- `Tests/MacroIoCTests.cs`
- `Tests/RotateCommandTests.cs`
- `Tests/RotateIoCTests.cs`
- `Tests/SendCommandTests.cs`
- `Tests/SendIoCTests.cs`
- `Tests/StartCommandTests.cs`
- `Tests/Tests.csproj`
- `Tests/VectorTests.cs`

## Дерево файлов `brndmgd/OOAnD@lab3/05_game_class`

- `.github/workflows/ci.yml`
- `.gitignore`
- `Common/core.dll`
- `Common/scopes.dll`
- `Game/Commands/ActionCommand.cs`
- `Game/Commands/AdvanceSchedulerDateCommand.cs`
- `Game/Commands/BeginGameQuantumCommand.cs`
- `Game/Commands/CommandInjectableCommand.cs`
- `Game/Commands/EmptyCommand.cs`
- `Game/Commands/GameCommand.cs`
- `Game/Commands/MacroCommand.cs`
- `Game/Commands/MoveCommand.cs`
- `Game/Commands/RotateCommand.cs`
- `Game/Commands/SendCommand.cs`
- `Game/Commands/SetSchedulerStartDateCommand.cs`
- `Game/Commands/ShootCommand.cs`
- `Game/Commands/StartCommand.cs`
- `Game/Commands/StopCommand.cs`
- `Game/Game.csproj`
- `Game/Interfaces/IAuthorizer.cs`
- `Game/Interfaces/ICommandInjectable.cs`
- `Game/Interfaces/ICommandReceiver.cs`
- `Game/Interfaces/IExceptionHandler.cs`
- `Game/Interfaces/IGameObject.cs`
- `Game/Interfaces/IGameObjectRepository.cs`
- `Game/Interfaces/IGameSchedulerQueue.cs`
- `Game/Interfaces/IIdGenerator.cs`
- `Game/Interfaces/IMovable.cs`
- `Game/Interfaces/IRotatable.cs`
- `Game/Interfaces/IShooter.cs`
- `Game/Interfaces/ITorpedoFactory.cs`
- `Game/IoC/CreateMacroCommandStrategy.cs`
- `Game/IoC/RegisterIoCDependencyActionsStart.cs`
- `Game/IoC/RegisterIoCDependencyActionsStop.cs`
- `Game/IoC/RegisterIoCDependencyAuthorizer.cs`
- `Game/IoC/RegisterIoCDependencyCommandInjectableCommand.cs`
- `Game/IoC/RegisterIoCDependencyGame.cs`
- `Game/IoC/RegisterIoCDependencyGameRepository.cs`
- `Game/IoC/RegisterIoCDependencyGameSchedulerQueue.cs`
- `Game/IoC/RegisterIoCDependencyMacroCommand.cs`
- `Game/IoC/RegisterIoCDependencyMacroMoveRotate.cs`
- `Game/IoC/RegisterIoCDependencyMoveCommand.cs`
- `Game/IoC/RegisterIoCDependencyRotateCommand.cs`
- `Game/IoC/RegisterIoCDependencySendCommand.cs`
- `Game/IoC/RegisterIoCDependencyShootCommand.cs`
- `Game/IoC/RegisterIoCDependencyTorpedo.cs`
- `Game/Models/Angle.cs`
- `Game/Models/GameSchedulerQueue.cs`
- `Game/Models/GameSchedulerState.cs`
- `Game/Models/IdGenerator.cs`
- `Game/Models/Torpedo.cs`
- `Game/Models/TorpedoFactory.cs`
- `Game/Models/TreeAuthorizer.cs`
- `Game/Models/Vector.cs`
- `OOAnD.sln`
- `README.md`
- `Tests/AngleTests.cs`
- `Tests/AuthorizerTests.cs`
- `Tests/CommandInjectableCommandTests.cs`
- `Tests/CommandInjectableIoCTests.cs`
- `Tests/CreateStrategyTests.cs`
- `Tests/EmptyCommandTests.cs`
- `Tests/GameObjectRepositoryTests.cs`
- `Tests/GameSchedulerQueueIoCTests.cs`
- `Tests/GameSchedulerQueueTests.cs`
- `Tests/GameTests.cs`
- `Tests/MacroCommandTests.cs`
- `Tests/MacroIoCTests.cs`
- `Tests/MacroMoveRotateIoCTests.cs`
- `Tests/MoveCommandTests.cs`
- `Tests/MoveIoCTests.cs`
- `Tests/RotateCommandTests.cs`
- `Tests/RotateIoCTests.cs`
- `Tests/SendCommandTests.cs`
- `Tests/SendIoCTests.cs`
- `Tests/ShootCommandTests.cs`
- `Tests/StartCommandTests.cs`
- `Tests/StopCommandTests.cs`
- `Tests/Tests.csproj`
- `Tests/TorpedoFactoryTests.cs`
- `Tests/TorpedoMoveTests.cs`
- `Tests/VectorTests.cs`

## Дерево файлов `brndmgd/OOAnD@lab4/collision`

- `.editorconfig`
- `.github/workflows/ci.yml`
- `.gitignore`
- `CollisionData/point.txt`
- `CollisionData/ship.txt`
- `CollisionData/torpedo.txt`
- `Common/core.dll`
- `Common/scopes.dll`
- `Game/Collision/PrecomputedCollisionChecker.cs`
- `Game/Collision/UniformGridSpatialIndex.cs`
- `Game/Commands/ActionCommand.cs`
- `Game/Commands/AdvanceSchedulerDateCommand.cs`
- `Game/Commands/BeginGameQuantumCommand.cs`
- `Game/Commands/CheckCollisionCommand.cs`
- `Game/Commands/CommandInjectableCommand.cs`
- `Game/Commands/EmptyCommand.cs`
- `Game/Commands/GameCommand.cs`
- `Game/Commands/MacroCommand.cs`
- `Game/Commands/MoveCommand.cs`
- `Game/Commands/RotateCommand.cs`
- `Game/Commands/SendCommand.cs`
- `Game/Commands/SetSchedulerStartDateCommand.cs`
- `Game/Commands/ShootCommand.cs`
- `Game/Commands/StartCommand.cs`
- `Game/Commands/StopCommand.cs`
- `Game/Commands/UpdateSpatialIndexCommand.cs`
- `Game/Game.csproj`
- `Game/Interfaces/IAuthorizer.cs`
- `Game/Interfaces/ICollidable.cs`
- `Game/Interfaces/ICollisionChecker.cs`
- `Game/Interfaces/ICommandInjectable.cs`
- `Game/Interfaces/ICommandReceiver.cs`
- `Game/Interfaces/IExceptionHandler.cs`
- `Game/Interfaces/IGameObject.cs`
- `Game/Interfaces/IGameObjectRepository.cs`
- `Game/Interfaces/IGameSchedulerQueue.cs`
- `Game/Interfaces/IIdGenerator.cs`
- `Game/Interfaces/IMovable.cs`
- `Game/Interfaces/IRotatable.cs`
- `Game/Interfaces/IShooter.cs`
- `Game/Interfaces/ISpatialIndex.cs`
- `Game/Interfaces/ITorpedoFactory.cs`
- `Game/IoC/CreateMacroCommandStrategy.cs`
- `Game/IoC/RegisterIoCDependencyActionsStart.cs`
- `Game/IoC/RegisterIoCDependencyActionsStop.cs`
- `Game/IoC/RegisterIoCDependencyAuthorizer.cs`
- `Game/IoC/RegisterIoCDependencyCollision.cs`
- `Game/IoC/RegisterIoCDependencyCommandInjectableCommand.cs`
- `Game/IoC/RegisterIoCDependencyGame.cs`
- `Game/IoC/RegisterIoCDependencyGameRepository.cs`
- `Game/IoC/RegisterIoCDependencyGameSchedulerQueue.cs`
- `Game/IoC/RegisterIoCDependencyMacroCommand.cs`
- `Game/IoC/RegisterIoCDependencyMacroMoveRotate.cs`
- `Game/IoC/RegisterIoCDependencyMoveCommand.cs`
- `Game/IoC/RegisterIoCDependencyRotateCommand.cs`
- `Game/IoC/RegisterIoCDependencySendCommand.cs`
- `Game/IoC/RegisterIoCDependencyShootCommand.cs`
- `Game/IoC/RegisterIoCDependencyTorpedo.cs`
- `Game/Models/Angle.cs`
- `Game/Models/GameSchedulerQueue.cs`
- `Game/Models/GameSchedulerState.cs`
- `Game/Models/IdGenerator.cs`
- `Game/Models/Ship.cs`
- `Game/Models/Torpedo.cs`
- `Game/Models/TorpedoFactory.cs`
- `Game/Models/TreeAuthorizer.cs`
- `Game/Models/Vector.cs`
- `OOAnD.sln`
- `README.md`
- `Tests/AngleTests.cs`
- `Tests/AuthorizerTests.cs`
- `Tests/CollisionTests.cs`
- `Tests/CommandInjectableCommandTests.cs`
- `Tests/CommandInjectableIoCTests.cs`
- `Tests/CreateStrategyTests.cs`
- `Tests/EmptyCommandTests.cs`
- `Tests/GameObjectRepositoryTests.cs`
- `Tests/GameSchedulerQueueIoCTests.cs`
- `Tests/GameSchedulerQueueTests.cs`
- `Tests/GameTests.cs`
- `Tests/MacroCommandTests.cs`
- `Tests/MacroIoCTests.cs`
- `Tests/MacroMoveRotateIoCTests.cs`
- `Tests/MoveCommandTests.cs`
- `Tests/MoveIoCTests.cs`
- `Tests/RotateCommandTests.cs`
- `Tests/RotateIoCTests.cs`
- `Tests/SendCommandTests.cs`
- `Tests/SendIoCTests.cs`
- `Tests/ShootCommandTests.cs`
- `Tests/StartCommandTests.cs`
- `Tests/StopCommandTests.cs`
- `Tests/Tests.csproj`
- `Tests/TorpedoFactoryTests.cs`
- `Tests/TorpedoMoveTests.cs`
- `Tests/VectorTests.cs`

## Дерево файлов `brndmgd/OOAnD@main`

- `.github/workflows/ci.yml`
- `.gitignore`
- `Common/core.dll`
- `Common/scopes.dll`
- `Game/Commands/CommandInjectableCommand.cs`
- `Game/Commands/EmptyCommand.cs`
- `Game/Commands/MacroCommand.cs`
- `Game/Commands/MoveCommand.cs`
- `Game/Commands/RotateCommand.cs`
- `Game/Commands/SendCommand.cs`
- `Game/Commands/StartCommand.cs`
- `Game/Commands/StopCommand.cs`
- `Game/Game.csproj`
- `Game/Interfaces/ICommandInjectable.cs`
- `Game/Interfaces/ICommandReceiver.cs`
- `Game/Interfaces/IMovable.cs`
- `Game/Interfaces/IRotatable.cs`
- `Game/IoC/CreateMacroCommandStrategy.cs`
- `Game/IoC/RegisterIoCDependencyActionsStart.cs`
- `Game/IoC/RegisterIoCDependencyActionsStop.cs`
- `Game/IoC/RegisterIoCDependencyCommandInjectableCommand.cs`
- `Game/IoC/RegisterIoCDependencyMacroCommand.cs`
- `Game/IoC/RegisterIoCDependencyMacroMoveRotate.cs`
- `Game/IoC/RegisterIoCDependencyMoveCommand.cs`
- `Game/IoC/RegisterIoCDependencyRotateCommand.cs`
- `Game/IoC/RegisterIoCDependencySendCommand.cs`
- `Game/Models/Angle.cs`
- `Game/Models/Vector.cs`
- `OOAnD.sln`
- `README.md`
- `Tests/AngleTests.cs`
- `Tests/CommandInjectableCommandTests.cs`
- `Tests/CommandInjectableIoCTests.cs`
- `Tests/CreateStrategyTests.cs`
- `Tests/EmptyCommandTests.cs`
- `Tests/MacroCommandTests.cs`
- `Tests/MacroIoCTests.cs`
- `Tests/MacroMoveRotateIoCTests.cs`
- `Tests/MoveCommandTests.cs`
- `Tests/MoveIoCTests.cs`
- `Tests/RotateCommandTests.cs`
- `Tests/RotateIoCTests.cs`
- `Tests/SendCommandTests.cs`
- `Tests/SendIoCTests.cs`
- `Tests/StartCommandTests.cs`
- `Tests/StopCommandTests.cs`
- `Tests/Tests.csproj`
- `Tests/VectorTests.cs`

## Ключевые исходники (выборка с lab2/19_action_start)

C# файлы:
- `Game/Commands/CommandInjectableCommand.cs`
- `Game/Commands/MacroCommand.cs`
- `Game/Commands/RotateCommand.cs`
- `Game/Commands/SendCommand.cs`
- `Game/Commands/StartCommand.cs`
- `Game/Interfaces/ICommandInjectable.cs`
- `Game/Interfaces/ICommandReceiver.cs`
- `Game/Interfaces/IRotatable.cs`
- `Game/IoC/RegisterIoCDependencyActionsStart.cs`
- `Game/IoC/RegisterIoCDependencyCommandInjectableCommand.cs`
- `Game/IoC/RegisterIoCDependencyMacroCommand.cs`
- `Game/IoC/RegisterIoCDependencyRotateCommand.cs`
- `Game/IoC/RegisterIoCDependencySendCommand.cs`
- `Game/Models/Angle.cs`
- `Game/Models/Vector.cs`
- `Tests/AngleTests.cs`
- `Tests/CommandInjectableCommandTests.cs`
- `Tests/CommandInjectableIoCTests.cs`
- `Tests/MacroCommandTests.cs`
- `Tests/MacroIoCTests.cs`
- `Tests/RotateCommandTests.cs`
- `Tests/RotateIoCTests.cs`
- `Tests/SendCommandTests.cs`
- `Tests/SendIoCTests.cs`
- `Tests/StartCommandTests.cs`
- `Tests/VectorTests.cs`

### `Game/Commands/MacroCommand.cs`
```csharp
using App;

namespace Game.Commands;

public class MacroCommand(ICommand[] commands) : ICommand
{
    public void Execute()
    {
        commands.ToList().ForEach(c => c.Execute());
    }
}
```

### `Game/Interfaces/ICommandInjectable.cs`
```csharp
using App;

public interface ICommandInjectable
{
    void Inject(ICommand command);
}

```

### `Game/Interfaces/ICommandReceiver.cs`
```csharp
using App;

namespace Game.Interfaces;

public interface ICommandReceiver
{
    void Receive(ICommand command);
}

```

### `Game/IoC/RegisterIoCDependencyActionsStart.cs`
```csharp
using App;
using Game.Interfaces;
using Game.IoC;
using Game.Commands;

namespace Game.IoC;

public class RegisterIoCDependencyActionsStart : ICommand
{
    public void Execute()
    {
        new RegisterIoCDependencyMacroCommand().Execute();
        new RegisterIoCDependencySendCommand().Execute();

        Ioc.Resolve<ICommand>("IoC.Register", "Actions.StartCommand",
            (object[] args) => new StartCommand((ICommand)args[0], (ICommandReceiver)args[1]))
            .Execute();

        Ioc.Resolve<ICommand>("IoC.Register", "Actions.Start", (object[] args) =>
        {
            var order = (IDictionary<string, object>)args[0];
            var target = order["target"];
            var command = (string)order["command"];
            var receiver = (ICommandReceiver)order["receiver"];

            var longOperation = Ioc.Resolve<ICommand>(command, new object[] { target });
            var startCommand = Ioc.Resolve<ICommand>("Actions.StartCommand", longOperation, receiver);

            return startCommand;
        }).Execute();
    }
}
```

### `Game/IoC/RegisterIoCDependencyCommandInjectableCommand.cs`
```csharp
using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.IoC;

public class RegisterIoCDependencyCommandInjectableCommand : ICommand
{
    public void Execute()
    {
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.CommandInjectable",
            (object[] args) => new CommandInjectableCommand()
        ).Execute();
    }
}

```

### `Game/IoC/RegisterIoCDependencyMacroCommand.cs`
```csharp
using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.IoC;

public class RegisterIoCDependencyMacroCommand : ICommand
{
    public void Execute()
    {
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Macro",
            (object[] args) => new MacroCommand((ICommand[])args[0])
        ).Execute();
    }
}
```

### `Game/IoC/RegisterIoCDependencyRotateCommand.cs`
```csharp
using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.IoC;

public class RegisterIoCDependencyRotateCommand : App.ICommand
{
    public void Execute()
    {
        Ioc.Resolve<App.ICommand>(
            "IoC.Register",
            "Commands.Rotate",
            (object[] args) =>
            {
                var gameObject = args[0];

                var adapter = Ioc.Resolve<IRotatable>("Adapters.IRotatable", gameObject);

                return new RotateCommand(adapter);
            }
        ).Execute();
    }
}
```

### `Game/IoC/RegisterIoCDependencySendCommand.cs`
```csharp
using App;
using Game.Commands;
using Game.Interfaces;

namespace Game.IoC;

public class RegisterIoCDependencySendCommand : ICommand
{
    public void Execute()
    {
        Ioc.Resolve<ICommand>(
            "IoC.Register",
            "Commands.Send",
            (object[] args) =>
            {
                var command = (ICommand)args[0];
                var receiver = (ICommandReceiver)args[1];
                return new SendCommand(command, receiver);
            }
        ).Execute();
    }
}

```

### `Game/Models/Angle.cs`
```csharp
namespace Game.Models
{
    public class Angle
    {
        public static readonly int Denominator = 8;
        public int Numerator { get; }

        public Angle(int numerator)
        {
            int n = numerator % Denominator;
            Numerator = n >= 0 ? n : n + Denominator;
        }

        public static Angle operator +(Angle left, Angle right)
        {
            return new Angle(left.Numerator + right.Numerator);
        }

        public static bool operator ==(Angle? left, Angle? right)
        {
            if (left is null) return right is null;
            return left.Equals(right);
        }

        public static bool operator !=(Angle? left, Angle? right)
        {
            return !(left == right);
        }

        public override bool Equals(object? obj)
        {
            if (ReferenceEquals(this, obj))
                return true;

            if (obj is Angle other)
                return Numerator == other.Numerator;

            return false;
        }

        public override int GetHashCode()
        {
            return Numerator.GetHashCode();
        }

        public static implicit operator double(Angle angle)
        {
            return 2 * Math.PI * angle.Numerator / Denominator;
        }
    }
}

```

### `Game/Models/Vector.cs`
```csharp
namespace Game.Models
{
    public class Vector
    {
        public int[] Coordinates { get; }
        public int Dimension => Coordinates.Length;

        public Vector(params int[] coordinates)
        {
            if (coordinates.Length == 0)
                throw new ArgumentException("Vector must have at least one coordinate.", nameof(coordinates));

            Coordinates = coordinates;
        }

        public Vector Add(Vector other)
        {
            if (Dimension != other.Dimension)
                throw new ArgumentException($"Cannot add vectors of different dimensions: {Dimension} != {other.Dimension}.");

            int[] result = Coordinates.Zip(other.Coordinates, (x, y) => x + y).ToArray();
            return new Vector(result);
        }

        public static Vector operator +(Vector left, Vector right)
        {
            return left.Add(right);
        }

        public override bool Equals(object? obj)
        {
            if (ReferenceEquals(this, obj))
                return true;

            if (obj is Vector other)
                return Coordinates.SequenceEqual(other.Coordinates);

            return false;
        }

        public static bool operator ==(Vector? left, Vector? right)
        {
            if (left is null) return right is null;
            return left.Equals(right);
        }

        public static bool operator !=(Vector left, Vector right) => !(left == right);

        public override int GetHashCode()
        {
            unchecked
            {
                return Coordinates.Aggregate(17, (hash, coord) => hash * 23 + coord.GetHashCode());
            }
        }
    }
}
```

### `Tests/AngleTests.cs`
```csharp
using Xunit;
using Game.Models;

namespace Tests;

public class AngleTests
{
    [Fact]
    public void Constructor_SetsNormalizedAngle()
    {
        var angle = new Angle(-5);
        var expected = new Angle(3);

        Assert.True(angle.Equals(expected));
    }

    [Fact]
    public void Add_Angles_ReturnsCorrectAngle()
    {
        var angle1 = new Angle(5);
        var angle2 = new Angle(7);

        var expected = new Angle(4);

        var result = angle1 + angle2;

        Assert.Equal(expected, result);
    }

    [Fact]
    public void Equals_ReturnsTrueForEqualAngles()
    {
        var angle1 = new Angle(15);
        var angle2 = new Angle(23);

        Assert.True(angle1.Equals(angle2));
    }

    [Fact]
    public void EqualityOperator_ReturnsTrueForEqualAngles()
    {
        var angle1 = new Angle(15);
        var angle2 = new Angle(23);

        Assert.True(angle1 == angle2);
    }

    [Fact]
    public void Equals_ReturnsFalseForUnequalAngles()
    {
        var angle1 = new Angle(1);
        var angle2 = new Angle(2);

        Assert.False(angle1.Equals(angle2));
    }

    [Fact]
    public void InequalityOperator_ReturnsTrueForUnequalAngles()
    {
        var angle1 = new Angle(1);
        var angle2 = new Angle(2);

        Assert.True(angle1 != angle2);
    }

    [Fact]
    public void GetHashCode_EquivalentAngles_ReturnsSameHashCode()
    {
        var angle1 = new Angle(15);
        var angle2 = new Angle(23);

        Assert.Equal(angle1.GetHashCode(), angle2.GetHashCode());
    }

    [Fact]
    public void GetHashCode_DifferentAngles_ReturnsDifferentHashCode()
    {
        var angle1 = new Angle(15);
        var angle2 = new Angle(25);

        Assert.NotEqual(angle1.GetHashCode(), angle2.GetHashCode());
    }

    [Fact]
    public void Equals_ReturnsTrueForSameReference()
    {
        var angle1 = new Angle(1);
        var angle2 = angle1;

        Assert.True(angle1.Equals(angle2));
    }

    [Fact]
    public void Equals_ReturnsFalseForNonAngleOrNull()
    {
        var angle = new Angle(1);

        Assert.False(angle.Equals(null));
        Assert.False(angle.Equals("string"));
    }

    [Fact]
    public void EqualityOperator_HandlesNullCorrectly()
    {
        Angle? nullAngle = null;
        var angle = new Angle(1);

        Assert.True(nullAngle == null);
        Assert.False(angle == null);
    }

    [Fact]
    public void ImplicitConversionToDouble_ReturnsCorrectValue()
    {
        var angle = new An
```

### `Tests/CommandInjectableIoCTests.cs`
```csharp
using App;
using App.Scopes;
using Game.IoC;
using Game.Commands;

namespace Tests;

public class CommandInjectableIoCTests
{
    public CommandInjectableIoCTests()
    {
        new InitCommand().Execute();
        var iocScope = Ioc.Resolve<object>("IoC.Scope.Create");
        Ioc.Resolve<App.ICommand>("IoC.Scope.Current.Set", iocScope).Execute();
    }

    [Fact]
    public void RegisterIoCDependency_CommandInjectable_ShouldResolveWithoutException()
    {
        var registerCommand = new RegisterIoCDependencyCommandInjectableCommand();
        registerCommand.Execute();

        var resolvedAsICommand = Ioc.Resolve<ICommand>("Commands.CommandInjectable");
        var resolvedAsInjectable = Ioc.Resolve<ICommandInjectable>("Commands.CommandInjectable");
        var resolvedAsConcrete = Ioc.Resolve<CommandInjectableCommand>("Commands.CommandInjectable");

        Assert.NotNull(resolvedAsICommand);
        Assert.NotNull(resolvedAsInjectable);
        Assert.NotNull(resolvedAsConcrete);
        Assert.IsType<CommandInjectableCommand>(resolvedAsConcrete);
    }
}

```
