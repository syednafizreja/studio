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

export function statusLabel(status) {
  return LABELS[status] || status;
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

export function renderDashboard(model) {
  const root = h("div", { class: "learn-dashboard" });
  if (model.unavailable) {
    root.append(h("p", {}, ["This browser did not keep the record. You can still use the lessons."]));
  }
  if (!model.started) {
    root.append(
      h("p", {}, ["No record is stored in this browser yet. Start in Studio, or open Course 01."]),
      h("p", { class: "learn-actions" }, [
        link("studio.html#/push", "Start in Studio"),
        " ",
        link(model.courseStart, "Open Course 01"),
      ]),
    );
  } else {
    root.append(
      h("p", { class: "learn-actions" }, [
        link(model.continueHref, `Continue: ${model.continueTitle}`),
      ]),
    );
    if (model.days) {
      root.append(h("p", {}, [`Opened on ${model.days} days in the last 7 days.`]));
    }
  }
  const courses = h("ul", { class: "learn-lines" });
  for (const course of model.courses) {
    courses.append(
      h("li", {}, [
        link(course.href, course.short),
        " ",
        `${course.marked} of ${course.total} lessons marked. ${course.mastery} mastery checks passed.`,
      ]),
    );
  }
  root.append(h("h3", {}, ["Courses"]), courses);
  root.append(
    h("h3", {}, ["Studio"]),
    h("p", {}, [
      `${model.studio.cleared} of ${model.studio.total} rooms cleared. `,
      link(model.studio.href, "Open the room map"),
    ]),
  );
  if (model.milestones.length) {
    const list = h("ul", { class: "learn-lines" });
    for (const line of model.milestones) list.append(h("li", {}, [line]));
    root.append(h("h3", {}, ["Milestones"]), list);
  }
  if (model.recent.length) {
    const list = h("ul", { class: "learn-lines" });
    for (const item of model.recent) list.append(h("li", {}, [link(item.href, item.title)]));
    root.append(h("h3", {}, ["Recently studied"]), list);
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
            "aria-label": `${lesson.title}. ${statusLabel(lesson.status)}`,
            title: `${lesson.title}. ${statusLabel(lesson.status)}`,
          }, [lesson.id]),
        ]),
      );
    }
    const recommends = course.recommends.length
      ? h("p", {}, ["Recommended first: ", ...course.recommends.flatMap((item, index) => [index ? ", " : "", link(item.href, item.title)]), ". The lesson stays open if you skip ahead."])
      : h("p", {}, ["No earlier course is required. The lesson stays open if you skip ahead."]);
    root.append(h("h3", {}, [course.short]), recommends, row);
  }
  const labs = h("ul", { class: "learn-lines" });
  for (const lab of model.labs) {
    const href = lab.publication === "planned" ? null : lab.href;
    labs.append(h("li", {}, [href ? link(href, lab.title) : lab.title, " ", status(lab.publication)]));
  }
  root.append(h("h3", {}, ["Laboratories"]), labs);
  const studies = h("ul", { class: "learn-lines" });
  for (const study of model.research) {
    studies.append(h("li", {}, [study.title, " ", status(study.publication)]));
  }
  root.append(h("h3", {}, ["Research case studies"]), studies);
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

function answerControl(side, id) {
  if (side.kind === "choice") {
    const group = h("div", { class: "learn-options", role: "radiogroup", "aria-label": "Answer" });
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
    h("label", { for: id }, ["Answer"]),
    h("input", { id, name: "answer", inputmode: "decimal", autocomplete: "off", "aria-label": "Answer" }),
  );
  return wrap;
}

export function renderCoursePanel(model) {
  const root = h("section", { class: "learn-panel", "aria-label": "Course progress" });
  root.append(
    h("p", {}, [
      `${model.marked} of ${model.total} lessons marked. ${model.mastery} mastery checks passed. Marking a lesson records completion. The mastery check on a lesson is separate.`,
    ]),
  );
  if (model.recommends.length) {
    root.append(h("p", {}, [
      "Recommended first: ",
      ...model.recommends.flatMap((item, index) => [index ? ", " : "", link(item.href, item.title)]),
      ". The lesson stays open if you skip ahead.",
    ]));
  }
  if (model.continueHref) {
    root.append(h("p", {}, [link(model.continueHref, `Continue: ${model.continueTitle}`)]));
  }
  const row = h("ol", { class: "learn-rooms" });
  for (const lesson of model.lessons) {
    row.append(h("li", {}, [
      h("a", {
        class: "learn-room",
        href: lesson.href,
        "data-state": lesson.status,
        "aria-label": `${lesson.title}. ${statusLabel(lesson.status)}`,
      }, [lesson.id]),
    ]));
  }
  root.append(row);
  return root;
}

export function renderLessonChrome(model) {
  const root = h("section", { class: "learn-panel", id: "learn-chrome", "aria-label": "Lesson progress" });
  root.append(h("p", {}, [
    status(model.status),
    " Marking the lesson records completion. The mastery check below is separate.",
  ]));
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
    if (model.feedback.worked) {
      form.append(disclosure("Worked example available", model.feedback.worked, model.feedback.openWorked));
    }
  }
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = new FormData(form);
    model.onSubmit(String(data.get("answer") || ""));
  });
  root.append(form);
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
      if (room.locked) {
        row.append(h("li", {}, [
          h("button", {
            type: "button",
            class: "studio-room",
            disabled: "disabled",
            "aria-label": `${room.title}, locked`,
          }, [room.label]),
        ]));
      } else {
        row.append(h("li", {}, [
          h("a", {
            class: "studio-room",
            href: room.href,
            "aria-label": room.current ? `${room.title}, current room` : room.title,
            ...(room.current ? { "aria-current": "true" } : {}),
          }, [room.label]),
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
