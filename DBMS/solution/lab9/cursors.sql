DROP FUNCTION IF EXISTS team_driver_points(integer);
DROP PROCEDURE IF EXISTS result_select(integer, integer, integer);
DROP PROCEDURE IF EXISTS fill_may();
DROP TABLE IF EXISTS may_results;

CREATE OR REPLACE PROCEDURE result_select(
    IN p_race_id integer,                  
    IN p_driver_id integer,
    IN p_car_id integer)
LANGUAGE plpgsql
AS $$
DECLARE
    v_race_id integer;                     -- поля одной строки из FETCH
    v_race_name varchar(100);
    v_driver_id integer;
    v_driver_name varchar(100);
    v_car_id integer;
    v_car_model varchar(50);
    v_position integer;
    v_points numeric(4,1);
    cur CURSOR FOR                         -- связанный курсор
        SELECT r.race_ID, r.name, d.driver_ID, d.name, c.car_ID, c.model,
               res.position, res.points
        FROM results res
        JOIN races r ON r.race_ID = res.race_ID
        JOIN drivers d ON d.driver_ID = res.driver_ID
        JOIN cars c ON c.car_ID = res.car_ID
        WHERE (p_race_id IS NULL OR res.race_ID = p_race_id)
          AND (p_driver_id IS NULL OR res.driver_ID = p_driver_id)
          AND (p_car_id IS NULL OR res.car_ID = p_car_id)
        ORDER BY res.race_ID, res.position;
BEGIN                                      
    OPEN cur;                              -- открыть выборку
    LOOP
        FETCH cur INTO v_race_id, v_race_name, v_driver_id, v_driver_name,
                       v_car_id, v_car_model, v_position, v_points;  -- взять строку
        EXIT WHEN NOT FOUND;               
        RAISE NOTICE 'Результат: %, %, %, %, %, %, %, %',
            v_race_id, v_race_name, v_driver_id, v_driver_name,
            v_car_id, v_car_model, v_position, v_points;  -- напечатать в Messages
    END LOOP;
    CLOSE cur;                             -- закрыть курсор
END;
$$;

-- Приёмник для задачи 2 (fill_may)
CREATE TABLE may_results (
    race_ID integer NOT NULL,
    driver_ID integer NOT NULL,
    car_ID integer NOT NULL,
    position integer NOT NULL,
    points numeric(4,1) NOT NULL,
    CONSTRAINT may_results_PK PRIMARY KEY (race_ID, driver_ID)
);


CREATE OR REPLACE PROCEDURE fill_may()
LANGUAGE plpgsql
AS $$
DECLARE
    v_race_id integer;                     -- поля одной строки из FETCH
    v_driver_id integer;
    v_car_id integer;
    v_position integer;
    v_points numeric(4,1);
    cur CURSOR FOR                         -- связанный курсор: запрос уже здесь
        SELECT res.race_ID, res.driver_ID, res.car_ID, res.position, res.points
        FROM results res
        JOIN races r ON r.race_ID = res.race_ID
        WHERE r.date BETWEEN DATE '2026-05-01' AND DATE '2026-05-31'  
        ORDER BY res.race_ID, res.position;
BEGIN                                      
    OPEN cur;                              -- открыть выборку
    LOOP
        FETCH cur INTO v_race_id, v_driver_id, v_car_id, v_position, v_points;
        EXIT WHEN NOT FOUND;              
        INSERT INTO may_results (race_ID, driver_ID, car_ID, position, points)
        VALUES (v_race_id, v_driver_id, v_car_id, v_position, v_points);  -- вставить строку
    END LOOP;
    CLOSE cur;                             -- закрыть курсор
END;
$$;

CREATE OR REPLACE FUNCTION team_driver_points(p_team_id integer)
RETURNS refcursor                          -- наружу отдаём курсор, не таблицу
LANGUAGE plpgsql
AS $$
DECLARE
    cur refcursor := 'team_driver_points_cur';  -- несвязанный;
BEGIN
    OPEN cur FOR                           -- запрос задаём при открытии
        SELECT d.driver_ID,
               d.name AS driver_name,
               t.team_ID,
               t.name AS team_name,
               COALESCE(SUM(res.points), 0)::numeric(8,1) AS total_points  -- сумма очков
        FROM drivers d
        JOIN teams t ON t.team_ID = d.team_ID
        LEFT JOIN results res ON res.driver_ID = d.driver_ID
        WHERE (p_team_id IS NULL OR d.team_ID = p_team_id)  -- NULL = все команды
        GROUP BY d.driver_ID, d.name, t.team_ID, t.name
        ORDER BY total_points DESC, d.driver_ID;
    RETURN cur;                            -- вызывающий читает FETCH ALL
END;
$$;
