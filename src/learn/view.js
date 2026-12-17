/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   DOM only. Numerical checks stay in the course modules. */

const LABELS = {
  "not-started": "Not started",
  "in-progress": "In progress",
  completed: "Completed",
  mastery: "Mastery demonstrated",
  available: "Available",
  partial: "Partially available",
  planned: "Planned",
  due: "Due",
  retry: "Retry",
  scheduled: "Scheduled",
};

const LESSON_LABELS = {
  "not-started": "Not visited",
  "in-progress": "Visited, not marked",
  completed: "Marked",
  mastery: "Mastery demonstrated",
};

export function statusLabel(status) {
  return LABELS[status] || status;
}

export function lessonStatusLabel(status) {
  return LESSON_LABELS[status] || statusLabel(status);
}

function h(tag, props = {}, kids = []) {
  const el = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) {
    if (value == null || value === false) continue;
    if (key === "class") el.className = value;
    else el.setAttribute(key, String(value));
  }
  for (const kid of kids) {
    if (kid == null) continue;
    el.append(typeof kid === "string" ? document.createTextNode(kid) : kid);
  }
  return el;
}

function status(state, text = statusLabel(state)) {
  return h("span", { class: "learn-status", "data-state": state }, [text]);
}

function link(href, text, label) {
  return h("a", { href, ...(label ? { "aria-label": label } : {}) }, [text]);
}

export function mount(target, ...nodes) {
  target.replaceChildren(...nodes.filter(Boolean));
}

function primaryLink(href, label, aria) {
  return h("a", {
    class: "learn-primary",
    href,
    "data-continue": "primary",
    "aria-label": aria || label,
  }, [label]);
}

export function renderDashboard(model) {
  const root = h("div", { class: "learn-dashboard" });
  if (model.unavailable) {
    root.append(h("p", { role: "status" }, ["This browser did not keep the record. You can still open the lessons."]));
  }

  const feature = h("section", { class: "learn-feature", "aria-label": "Continue learning" });
  const destination = model.destination;
  if (!model.started) {
    feature.append(
      h("h3", {}, ["Start here"]),
      h("p", {}, ["No course progress is stored in this browser yet. Nothing on this page is a last lesson or a learning history."]),
      h("p", { class: "learn-actions" }, [
        primaryLink(destination.href, destination.label, destination.ariaLabel),
        link(model.courseStart, "Open Course 01", "Open Course 01. Engineering Mathematics and Computational Foundations."),
        link(model.pathsHref, "Learning pathways", "Learning pathways"),
      ]),
    );
  } else if (destination.lessonTitle) {
    feature.append(
      h("h3", {}, ["Continue learning"]),
      h("p", { class: "learn-kicker" }, [`${destination.courseShort}. ${destination.courseTitle}`]),
      h("p", { class: "learn-lesson" }, [destination.lessonTitle]),
      h("p", {}, [`Lesson ${destination.lessonId}. ${destination.courseSentence}`]),
      h("p", { class: "learn-actions" }, [primaryLink(destination.href, destination.label, destination.ariaLabel)]),
    );
  } else {
    feature.append(
      h("h3", {}, [destination.label]),
      h("p", {}, [destination.detail || "There is no unfinished lesson to resume."]),
      h("p", { class: "learn-actions" }, [primaryLink(destination.href, destination.label, destination.ariaLabel)]),
    );
  }
  root.append(feature);

  const overview = model.overview;
  const counts = h("dl", { class: "learn-counts" });
  for (const [name, value] of [
    ["Courses started", overview.coursesStarted],
    ["Courses completed", overview.coursesCompleted],
    ["Lessons marked", overview.lessonsMarked],
    ["Lessons mastered", overview.lessonsMastered],
  ]) {
    counts.append(h("div", {}, [h("dt", {}, [name]), h("dd", {}, [String(value)])]));
  }
  root.append(h("section", { "aria-label": "Learning overview" }, [
    h("h3", {}, ["Overview"]),
    h("p", { class: "learn-note" }, ["A course is completed when every lesson is marked or a mastery check is passed. Those counts are separate. A visit is not a mark, and a laboratory is not a lesson."]),
    counts,
  ]));

  const filters = h("div", { class: "learn-filters", role: "group", "aria-label": "Show courses" });
  for (const filter of model.filters) {
    const button = h("button", {
      type: "button",
      "aria-pressed": filter.pressed ? "true" : "false",
    }, [filter.label]);
    button.addEventListener("click", () => model.onFilter(filter.id));
    filters.append(button);
  }
  const rows = h("ol", { class: "learn-course-rows" });
  if (!model.courses.length) {
    rows.append(h("li", { class: "learn-empty" }, [model.emptyCourses]));
  }
  for (const course of model.courses) {
    const action = h("a", {
      class: course.actionPrimary ? "learn-primary" : "learn-row-action",
      href: course.actionHref,
      "aria-label": course.actionAria,
      ...(course.actionPrimary ? { "data-continue": "primary" } : { "data-continue": "course" }),
    }, [course.actionLabel]);
    rows.append(h("li", { class: "learn-course-row" }, [
      h("span", { class: "learn-idx" }, [course.idx]),
      h("div", { class: "learn-course-copy" }, [
        h("a", { href: course.href }, [course.title]),
        h("p", {}, [`${course.pathway}. ${course.sentence}`]),
      ]),
      action,
    ]));
  }
  const courseSection = h("section", { "aria-label": "Course progress" }, [
    h("h3", {}, ["Courses"]),
    filters,
    rows,
  ]);

  const paths = h("ol", { class: "learn-path-rows" });
  for (const path of model.pathways) {
    const name = path.href ? link(path.href, path.title) : path.title;
    paths.append(h("li", {}, [
      h("span", { class: "learn-idx" }, [path.id]),
      " ",
      name,
      " ",
      h("span", { class: "learn-state" }, [path.text]),
    ]));
  }
  const pathSection = h("section", { "aria-label": "Pathway progress" }, [
    h("h3", {}, ["Pathways"]),
    h("p", { class: "learn-note" }, ["All twelve pathways are available."]),
    paths,
  ]);
  const byCourse = h("details", { class: "learn-fold" });
  byCourse.append(
    h("summary", {}, ["Each course and pathway"]),
    courseSection,
    pathSection,
  );
  root.append(byCourse);

  root.append(h("section", { "aria-label": "Studio" }, [
    h("h3", {}, ["Studio"]),
    h("p", {}, [
      `${model.studio.cleared} of ${model.studio.total} rooms cleared. Studio rooms are separate from course lessons. `,
      link(model.studio.href, "Open Studio"),
    ]),
  ]));

  if (model.recent.length) {
    const list = h("ol", { class: "learn-lines" });
    for (const item of model.recent) list.append(h("li", {}, [link(item.href, item.title)]));
    root.append(h("section", { "aria-label": "Recently opened lessons" }, [
      h("h3", {}, ["Recently opened"]),
      list,
    ]));
  }
  return root;
}

export function renderAcademyMap(model) {
  const root = h("div", { class: "learn-map" });
  const paths = h("ol", { class: "learn-lines" });
  for (const item of model.pathways) {
    const href = item.publication === "available" || item.publication === "partial" ? item.href : null;
    const name = href ? link(href, item.title) : item.title;
    paths.append(h("li", {}, [item.id, " ", name, " ", status(item.publication)]));
  }
  root.append(h("h3", {}, ["Pathways"]), paths);
  for (const course of model.courses) {
    const row = h("ol", { class: "learn-rooms" });
    for (const lesson of course.lessons) {
      row.append(
        h("li", {}, [
          h("a", {
            class: "learn-room",
            href: lesson.href,
            "data-state": lesson.status,
            "aria-label": `${lesson.title}. ${lessonStatusLabel(lesson.status)}`,
            title: `${lesson.title}. ${lessonStatusLabel(lesson.status)}`,
          }, [lesson.id]),
        ]),
      );
    }
    const required = course.required || [];
    const review = course.review || [];
    const recommends = required.length
      ? h("p", {}, ["Required to begin: ", ...required.flatMap((item, index) => [index ? ", " : "", link(item.href, item.title)]), ". The lesson stays open if you skip ahead."])
      : h("p", {}, ["No earlier course is required. The lesson stays open if you skip ahead."]);
    const reviewLine = review.length
      ? h("p", {}, ["Helpful review, not a gate: ", ...review.flatMap((item, index) => [index ? ", " : "", link(item.href, item.title)]), "."])
      : null;
    root.append(h("h3", {}, [course.short]), recommends, ...(reviewLine ? [reviewLine] : []), row);
  }
  const labs = h("ul", { class: "learn-lines" });
  for (const lab of model.labs) {
    const href = lab.publication === "planned" ? null : lab.href;
    labs.append(h("li", {}, [href ? link(href, lab.title) : lab.title, " ", status(lab.publication)]));
  }
  root.append(h("h3", {}, ["Laboratories"]), labs);
  const studies = h("ul", { class: "learn-lines" });
  for (const study of model.research) {
    const name = study.href && study.publication === "available" ? link(study.href, study.title) : study.title;
    studies.append(h("li", {}, [name, " ", status(study.publication), study.kind === "dossier" ? ". Published dossier. The study is not rerun here." : ""]));
  }
  root.append(h("h3", {}, ["Research dossiers"]), studies);
  if (model.campaigns?.length) {
    const campaigns = h("ul", { class: "learn-lines" });
    for (const campaign of model.campaigns) {
      campaigns.append(h("li", {}, [campaign.title, " ", status(campaign.publication), ". Interactive campaign. Not a published reproduction."]));
    }
    root.append(h("h3", {}, ["Interactive campaigns"]), campaigns);
  }
  return root;
}

export function renderReviews(cards, onAnswer) {
  const root = h("div", { class: "learn-reviews" });
  if (!cards.length) {
    root.append(h("p", {}, ["No concept is due for review."]));
    return root;
  }
  root.append(h("h3", {}, ["Review queue"]));
  for (const card of cards) {
    const block = h("article", { class: "learn-review" });
    block.append(
      h("p", {}, [status(card.queue), ". ", card.course, ". ", link(card.href, "Source lesson")]),
      h("p", {}, [card.prompt]),
    );
    if (card.feedback) {
      block.append(h("p", { class: "learn-feedback", "data-feedback": card.feedback.tone, role: "status" }, [card.feedback.message]));
    }
    if (card.ask) {
      const form = h("form", { class: "learn-check" });
      form.append(answerControl(card.problem, `review-${card.id}`));
      form.append(h("button", { type: "submit" }, ["Check review"]));
      form.addEventListener("submit", (event) => {
        event.preventDefault();
        const data = new FormData(form);
        onAnswer(card.id, String(data.get("answer") || ""));
      });
      block.append(form);
    }
    root.append(block);
  }
  return root;
}

export function renderPractice(model) {
  const root = h("section", { class: "learn-panel", id: model.id, "aria-label": model.label });
  root.append(h("h2", {}, [model.title]), h("p", {}, [model.note]));
  model.items.forEach((item, index) => {
    const block = h("div", { class: "learn-practice" });
    block.append(h("h3", {}, [item.title || `Item ${index + 1}`]));
    block.append(h("p", { id: `${model.id}-prompt-${index}` }, [item.prompt]));
    const form = h("form", { class: "learn-check" });
    if (item.rubric) {
      const list = h("ul", {});
      item.rubric.forEach((line) => list.append(h("li", {}, [line])));
      form.append(list);
      const reasonId = `${model.id}-reason-${index}`;
      form.append(h("label", { for: reasonId }, ["Written reasoning. This box is not marked and it is not an oral defence."]));
      const box = h("textarea", { id: reasonId, name: "reason", rows: "6" });
      if (item.draft) box.value = item.draft;
      form.append(box);
    }
    form.append(answerControl(item, `${model.id}-answer-${index}`));
    form.append(h("button", { type: "submit" }, ["Check"]));
    if (item.feedback) {
      form.append(h("p", {
        id: `${model.id}-status-${index}`,
        role: "status",
        tabindex: "-1",
        "aria-live": "polite",
        "data-feedback": item.feedback.tone,
      }, [item.feedback.message]));
    }
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      const data = new FormData(form);
      model.onSubmit(index, String(data.get("answer") || ""), String(data.get("reason") || ""));
    });
    block.append(form);
    root.append(block);
  });
  return root;
}

function describedBy(id) {
  if (id === "learn-answer") return "learn-prompt";
  const prefix = "learn-practice-answer-";
  if (id.startsWith(prefix)) return `learn-practice-prompt-${id.slice(prefix.length)}`;
  return "";
}

function answerControl(side, id) {
  if (side.kind === "choice") {
    const group = h("div", {
      class: "learn-options",
      role: "radiogroup",
      "aria-label": "Answer",
      ...(describedBy(id) ? { "aria-describedby": describedBy(id) } : {}),
    });
    side.options.forEach((option, index) => {
      const inputId = `${id}-${index}`;
      const label = h("label", { class: "learn-option", for: inputId });
      label.append(h("input", { type: "radio", name: "answer", value: option.value, id: inputId }), h("span", {}, [option.label]));
      group.append(label);
    });
    return group;
  }
  const wrap = h("p", { class: "learn-entry" });
  wrap.append(
    h("label", { for: id }, [side.unit ? `Answer, in ${side.unit}` : "Answer"]),
    h("input", {
      id,
      name: "answer",
      inputmode: "decimal",
      autocomplete: "off",
      "aria-label": side.unit ? `Answer, in ${side.unit}` : "Answer",
      ...(describedBy(id) ? { "aria-describedby": describedBy(id) } : {}),
    }),
  );
  return wrap;
}

export function renderCoursePanel(model) {
  const root = h("section", { class: "learn-panel", "aria-label": "Course progress" });
  if (model.sentence) root.append(h("p", {}, [model.sentence]));
  if (model.continueHref) {
    root.append(h("p", { class: "learn-actions" }, [
      primaryLink(model.continueHref, model.continueLabel, model.continueAria),
    ]));
  }
  root.append(h("p", { class: "learn-note" }, [
    "Marking a lesson records completion in this browser. A numeric or choice check is formative. An explain box stores a short written response and is not an oral defence. A project and a defence use a separate rubric. A visit is not a mark.",
  ]));
  if (model.required?.length) {
    root.append(h("p", {}, [
      "Required to begin: ",
      ...model.required.flatMap((item, index) => [index ? ", " : "", link(item.href, item.title)]),
      ". The lesson stays open if you skip ahead.",
    ]));
  } else if (model.recommends?.length) {
    root.append(h("p", {}, [
      "Required to begin: ",
      ...model.recommends.flatMap((item, index) => [index ? ", " : "", link(item.href, item.title)]),
      ". The lesson stays open if you skip ahead.",
    ]));
  }
  if (model.review?.length) {
    root.append(h("p", {}, [
      "Helpful review, not a gate: ",
      ...model.review.flatMap((item, index) => [index ? ", " : "", link(item.href, item.title)]),
      ".",
    ]));
  }
  if (model.localHref && model.localHref !== model.continueHref) {
    root.append(h("p", {}, [link(model.localHref, model.localLabel, model.localAria)]));
  }
  return root;
}

export function renderLessonChrome(model) {
  const root = h("section", { class: "learn-panel", id: "learn-chrome", "aria-label": "Lesson progress" });
  if (model.continueHref) {
    root.append(h("p", { class: "learn-actions" }, [
      primaryLink(model.continueHref, model.continueLabel, model.continueAria),
    ]));
  }
  if (model.objective) root.append(h("p", {}, [`Objective: ${model.objective}`]));
  if (model.previous) {
    root.append(h("p", {}, [
      "Recommended first: ",
      link(model.previous.href, model.previous.title),
      ". The lesson stays open if you skip ahead.",
    ]));
  } else {
    root.append(h("p", {}, ["The lesson stays open if you skip ahead."]));
  }
  return root;
}

export function renderMastery(model) {
  const root = h("section", { class: "learn-panel learn-mastery", "aria-label": "Mastery check" });
  root.append(h("h2", {}, ["Mastery check"]), h("p", {}, ["One calculation. The lesson above is the full argument."]));
  if (!model.problem) {
    root.append(h("p", {}, ["This lesson has no separate mastery check."]));
    return root;
  }
  if (model.done) {
    root.append(
      h("p", { class: "learn-feedback", "data-feedback": "mastery", role: "status" }, ["Mastery check passed."]),
      h("p", {}, [model.takeaway]),
    );
    if (model.next) root.append(h("p", {}, [link(model.next.href, model.next.title)]));
    return root;
  }
  const side = model.side;
  root.append(h("p", { id: "learn-prompt" }, [side.prompt]), h("p", {}, [model.tolerance]));
  const form = h("form", { class: "learn-check" });
  form.append(answerControl(side, "learn-answer"));
  form.append(h("button", { type: "submit" }, ["Check"]));
  if (model.feedback) {
    const live = h("div", {
      id: "learn-feedback",
      tabindex: "-1",
      "aria-live": "polite",
      "data-feedback": model.feedback.tone,
    }, [
      h("p", { class: "learn-feedback-title" }, [model.feedback.title]),
      model.feedback.extra ? h("p", { class: "learn-feedback-title" }, [model.feedback.extra]) : null,
      h("p", {}, [model.feedback.message]),
    ]);
    form.append(live);
    if (model.feedback.hint) {
      form.append(disclosure("Hint available", model.feedback.hint, model.feedback.openHint));
    }
    if (model.feedback.step) {
      form.append(disclosure("Intermediate step", model.feedback.step, model.feedback.openStep));
    }
    if (model.feedback.near) {
      form.append(disclosure("Near-worked structure", model.feedback.near, model.feedback.openNear));
    }
    if (model.feedback.worked) {
      form.append(disclosure("Worked solution", model.feedback.worked, model.feedback.openWorked));
    }
  }
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = new FormData(form);
    model.onSubmit(String(data.get("answer") || ""));
  });
  root.append(form);
  if (model.canReveal && !model.feedback?.worked) {
    const reveal = h("button", { type: "button", id: "learn-reveal" }, ["Show the worked solution"]);
    reveal.addEventListener("click", () => model.onReveal());
    root.append(reveal);
  }
  if (model.feedback?.invalid) {
    const field = form.querySelector("input");
    if (field) field.setAttribute("aria-invalid", "true");
  }
  return root;
}

function disclosure(summary, text, open) {
  return h("details", open ? { open: "open" } : {}, [
    h("summary", {}, [summary]),
    h("p", {}, [text]),
  ]);
}

function statusWord(room) {
  if (room.cleared) return "Cleared";
  if (room.skipped) return "Skipped";
  if (room.locked) return "Locked";
  if (room.current) return "Current";
  return "Open";
}

export function renderStudioMap(model) {
  const root = h("div", {});
  root.append(
    h("h2", { id: "studio-map-heading" }, ["Studio map"]),
    h("p", {}, [`${model.cleared} of ${model.total} rooms cleared.`]),
    h("p", {}, [model.currentTitle]),
    h("p", {}, [model.objective]),
  );
  for (const chapter of model.chapters) {
    root.append(h("h3", {}, [`${chapter.title}. ${chapter.cleared} of ${chapter.total} cleared.`]));
    root.append(h("p", {}, [chapter.place]));
    const row = h("ol", { class: "learn-rooms" });
    for (const room of chapter.rooms) {
      const word = statusWord(room);
      const objective = room.objective ? h("span", { class: "room-objective" }, [room.objective]) : "";
      if (room.locked) {
        row.append(h("li", {}, [
          h("button", {
            type: "button",
            class: "studio-room",
            disabled: "disabled",
            "aria-label": `${room.title}, ${word}`,
          }, [room.label]),
          h("span", { class: "status-word" }, [word]),
          objective,
        ]));
      } else {
        row.append(h("li", {}, [
          h("a", {
            class: "studio-room",
            href: room.href,
            "aria-label": `${room.title}, ${word}`,
            ...(room.current ? { "aria-current": "true" } : {}),
          }, [room.label]),
          h("span", { class: "status-word" }, [word]),
          objective,
        ]));
      }
    }
    root.append(row);
  }
  if (!model.next) {
    root.append(h("p", {}, ["This is the last room."]));
  } else if (model.next.open) {
    root.append(h("p", {}, ["Next room: ", link(model.next.href, model.next.title)]));
  } else {
    root.append(h("p", {}, [`Next room: ${model.next.title}. Clear the previous room to open this one.`]));
  }
  return root;
}
