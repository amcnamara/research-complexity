import Std

/- A local head on the integer line after marker arrival. The control
   value includes its head position. Each step writes at the old head.
   A visit places no condition on the side of its landing configuration. -/
namespace MovingBoundary

abbrev Tape (A : Type) := Int → A
abbrev Region := Int → Bool

variable {C A : Type}

structure Machine (C A : Type) where
  head : C → Int
  step : C → A → C → A → Prop

def write (t : Tape A) (x : Int) (a : A) : Tape A :=
  fun y => if y = x then a else t y

def mix (z : Region) (r d : Tape A) : Tape A :=
  fun y => if z y then d y else r y

theorem switch (z z' : Region) (r d : Tape A)
    (snap : ∀ x, z x ≠ z' x → r x = d x) : mix z r d = mix z' r d := by
  funext x
  by_cases h : z x = z' x
  · simp [mix, h]
  · simp [mix, snap x h]

/-- A finite visit can also be a fragment at the start or end of a period.
    With the all-true predicate this is a finite execution. -/
inductive Visit (M : Machine C A) (allowed : Int → Prop) :
    C → Tape A → C → Tape A → Prop where
  | empty (c t) : Visit M allowed c t c t
  | step {c t c' a c'' u}
      (can : allowed (M.head c)) (legal : M.step c (t (M.head c)) c' a)
      (rest : Visit M allowed c' (write t (M.head c) a) c'' u) :
      Visit M allowed c t c'' u

abbrev Run (M : Machine C A) := Visit M (fun _ => True)
variable {M : Machine C A} {c e f : C} {r d r' d' r'' d'' : Tape A}

theorem append {u v w : Tape A} (p : Run M c u e v) (q : Run M e v f w) :
    Run M c u f w := by
  induction p with
  | empty => exact q
  | step can legal _ ih => exact .step can legal (ih q)

/-- Choose the local tape for a given side, keeping the other tape fixed. -/
def combine (z : Region) (side : Bool) (other t : Tape A) :=
  if side then mix z other t else mix z t other

private theorem access (z : Region) (side : Bool) (other t : Tape A)
    (x : Int) (owns : z x = side) :
    combine z side other t x = t x := by
  cases side <;> simp [combine, mix, owns]

private theorem change (z : Region) (side : Bool) (other t : Tape A)
    (x : Int) (a : A) (owns : z x = side) :
    combine z side other (write t x a) = write (combine z side other t) x a := by
  funext y
  by_cases h : y = x
  · subst y
    rw [access z side other _ _ owns]
    simp [write]
  · cases side <;> simp [write, combine, mix, h]

theorem liftVisit {z : Region} {side : Bool} {t u : Tape A}
    (p : Visit M (fun x => z x = side) c t e u) (other : Tape A) :
    Run M c (combine z side other t) e (combine z side other u) := by
  induction p with
  | empty => exact .empty _ _
  | @step c t c' a _ _ can legal _ ih =>
    rw [change z side other t _ a can] at ih
    exact .step trivial (by rw [access z side other t _ can]; exact legal) ih

theorem unchanged {z : Region} {side : Bool} {t u : Tape A}
    (p : Visit M (fun x => z x = side) c t e u) (x : Int) (away : z x ≠ side) :
    u x = t x := by
  induction p with
  | empty => rfl
  | @step c t _ a _ _ can _ _ ih =>
    have h : x ≠ M.head c := fun eq => away (eq.symm ▸ can)
    exact ih.trans (by simp [write, h])

/-- Both visits use the same ports. Neither their lengths nor their
    sequences of writes need agree. The chosen visit supplies all steps. -/
theorem pair {z : Region} {side : Bool}
    (ref : Visit M (fun x => z x = side) c r e r')
    (don : Visit M (fun x => z x = side) c d e d') :
    Run M c (mix z r d) e (mix z r' d') := by
  cases side
  · have h : mix z r' d' = mix z r' d := by
      funext x
      cases hx : z x with
      | false => simp [mix, hx]
      | true => simp [mix, hx, unchanged don x (by simp [hx])]
    rw [h]
    exact liftVisit ref d
  · have h : mix z r' d' = mix z r d' := by
      funext x
      cases hx : z x with
      | true => simp [mix, hx]
      | false => simp [mix, hx, unchanged ref x (by simp [hx])]
    rw [h]
    exact liftVisit don r

/-- Visit ports and changing regions. A switch has no duration, even if
    it reassigns the cell underneath the head. -/
inductive Matched (M : Machine C A) :
    Region → C → Tape A → Tape A → Region → C → Tape A → Tape A → Prop where
  | done (z c r d) : Matched M z c r d z c r d
  | move {z c r d side e r' d' z' f r'' d''}
      (ref : Visit M (fun x => z x = side) c r e r')
      (don : Visit M (fun x => z x = side) c d e d')
      (rest : Matched M z e r' d' z' f r'' d'') :
      Matched M z c r d z' f r'' d''
  | swap {z w c r d z' e r' d'}
      (snap : ∀ x, z x ≠ w x → r x = d x)
      (rest : Matched M w c r d z' e r' d') :
      Matched M z c r d z' e r' d'

theorem replay {z w : Region} (p : Matched M z c r d w e r' d') :
    Run M c (mix z r d) e (mix w r' d') := by
  induction p with
  | done => exact .empty _ _
  | move ref don _ ih => exact append (pair ref don) ih
  | swap snap _ ih => rw [switch _ _ _ _ snap]; exact ih

theorem handoff {z w : Region} (p : Matched M z c r d w e r' d')
    (endImage : ∀ x, w x = true → r' x = d' x) :
    Run M c (mix z r d) e r' := by
  have h : mix w r' d' = r' := by
    funext x
    cases hx : w x with
    | false => simp [mix, hx]
    | true => simp [mix, hx, endImage x hx]
  rw [← h] -- only the output tape is changed
  exact replay p

#print axioms switch
#print axioms pair
#print axioms replay
#print axioms handoff
end MovingBoundary
