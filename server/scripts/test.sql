SELECT *, SUM(
    CASE
        WHEN title = \''+query+'\' THEN 2
        WHEN title LIKE \'%'+query+'%\' THEN 1
        ELSE 0
    END
    CASE
        WHEN description = \''+query+'\' THEN 2
        WHEN description LIKE \'%'+query+'%\' THEN 1
        ELSE 0
    END
    CASE
        WHEN career_level = \''+query+'\' THEN 2
        WHEN career_level LIKE \'%'+query+'%\' THEN 1
        ELSE 0
    END
    CASE
        WHEN level = \''+query+'\' THEN 2
        WHEN level LIKE \'%'+query+'%\' THEN 1
        ELSE 0
    END
    CASE
        WHEN pay_frequency = \''+query+'\' THEN 2
        WHEN pay_frequency LIKE \'%'+query+'%\' THEN 1
        ELSE 0
    END
    CASE
        WHEN location = \''+query+'\' THEN 2
        WHEN location LIKE \'%'+query+'%\' THEN 1
        ELSE 0
    END
    CASE
        WHEN requirements = \''+query+'\' THEN 2
        WHEN requirements LIKE \'%'+query+'%\' THEN 1
        ELSE 0
    END
    CASE
        WHEN residency_requirement = \''+query+'\' THEN 2
        WHEN residency_requirement LIKE \'%'+query+'%\' THEN 1
        ELSE 0
    END
) as relevance
FROM jobs
ORDER BY relevance DESC
having relevance > 0
