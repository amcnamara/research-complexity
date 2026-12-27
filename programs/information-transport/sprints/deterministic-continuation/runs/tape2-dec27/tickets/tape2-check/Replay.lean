import Std

/-!
Local checks for exchanging the visits of one tile before the last bit.
The input is extended arbitrarily beyond the cut. The use here is only for
steps on binary letters. A move bound is needed to find cheap records, but
replay works even if the displacement is any function of the local data.
-/
namespace RetentionCheck

abbrev Tape (Γ : Type) := Int → Γ
abbrev Word := Nat → Bool
abbrev Tile := Int → Bool

structure Port (Q : Type) where
  state : Q
  head : Int
  cursor : Nat

structure Action (Q Γ : Type) where
  state : Q
  write : Γ
  move : Int
  advance : Bool

abbrev Rule (Q Γ : Type) := Q → Bool → Γ → Action Q Γ

variable {Q Γ : Type}

def after (p : Port Q) (a : Action Q Γ) : Port Q :=
  ⟨a.state, p.head + a.move, p.cursor + (if a.advance then 1 else 0)⟩

def edit (u : Tape Γ) (i : Int) (s : Γ) : Tape Γ :=
  fun j => if j = i then s else u j

/-- Restrict the scanned positions, with no restriction on the last landing. -/
inductive Run (m : Rule Q Γ) (x : Word) (allowed : Int → Prop) :
    Port Q → Tape Γ → Port Q → Tape Γ → Prop
  | stop {p u} : Run m x allowed p u p u
  | step {p u q v a} (site : allowed p.head)
      (localStep : m p.state (x p.cursor) (u p.head) = a)
      (rest : Run m x allowed (after p a) (edit u p.head a.write) q v) :
      Run m x allowed p u q v

def patch (t : Tile) (u v : Tape Γ) : Tape Γ :=
  fun i => if t i then u i else v i

variable {m : Rule Q Γ} {x y z : Word} {s : Int → Prop}
variable {p q r : Port Q} {u u' v v' w : Tape Γ} {t : Tile}

theorem Run.monotone (path : Run m x s p u q v) :
    p.cursor ≤ q.cursor := by
  induction path with
  | stop => exact Nat.le_refl _
  | step _ _ _ ih => exact Nat.le_trans (Nat.le_add_right _ _) ih

theorem Run.join (first : Run m x s p u q v) (second : Run m x s q v r w) :
    Run m x s p u r w := by
  induction first with
  | stop => exact second
  | step site law _ ih => exact .step site law (ih second)

/-- The input interval is closed on the right, so zero-advance visits
    and pauses on the following letter are covered too. -/
def Matches (x z : Word) (p q : Port Q) : Prop :=
  ∀ i, p.cursor ≤ i → i ≤ q.cursor → z i = x i

theorem Run.transport (path : Run m x (fun i => t i = true) p u q v)
    (letters : Matches x z p q) (outside : Tape Γ) :
    Run m z (fun _ => True) p (patch t u outside) q (patch t v outside) := by
  induction path with
  | stop => exact .stop
  | @step p u q v a site law tail ih =>
    have le : p.cursor ≤ (after p a).cursor := Nat.le_add_right _ _
    have h := letters p.cursor (Nat.le_refl _) (Nat.le_trans le tail.monotone)
    have comm : edit (patch t u outside) p.head a.write =
        patch t (edit u p.head a.write) outside := by
      funext j
      by_cases eq : j = p.head
      · subst j
        simp [patch, edit, site]
      · simp [patch, edit, eq]
    refine .step (a := a) trivial ?_ ?_
    · simpa [patch, h, site] using law
    · rw [comm]
      exact ih (fun i a b => letters i (Nat.le_trans le a) b)

theorem Run.untouched (path : Run m x s p u q v)
    (i : Int) (off : ¬s i) : v i = u i := by
  induction path with
  | stop => rfl
  | @step p u _ _ _ site _ _ ih =>
    have ne : i ≠ p.head := fun e => off (e.symm ▸ site)
    simpa [edit, ne] using ih

/-- Pair visits from two runs in their local order. Between visits both
    paths may move anywhere outside the tile. They share only public ports.
    The mixed input takes the donor's letters inside, the reference's
    letters outside. There is no synchronization of step counts. -/
inductive Aligned (m : Rule Q Γ) (t : Tile) (x y z : Word) :
    Port Q → Tape Γ → Tape Γ → Port Q → Tape Γ → Tape Γ → Prop
  | done {p u v} : Aligned m t x y z p u v p u v
  | part {p q r u u' u'' v v' v''} (side : Bool)
      (ref : Run m x (fun i => t i = side) p u q u')
      (donor : Run m y (fun i => t i = side) p v q v')
      (letters : Matches (if side then y else x) z p q)
      (tail : Aligned m t x y z q u' v' r u'' v'') :
      Aligned m t x y z p u v r u'' v''

private theorem swapPatch (t : Tile) (u v : Tape Γ) :
    patch (fun i => !(t i)) u v = patch t v u := by
  funext i
  cases h : t i <;> simp [patch, h]

theorem Aligned.weave (h : Aligned m t x y z p u v q u' v') :
    Run m z (fun _ => True) p (patch t v u) q (patch t v' u') := by
  induction h with
  | done => exact .stop
  | @part p q r u u' u'' v v' v'' side ref donor letters _ ih =>
    apply Run.join _ ih
    cases side with
    | true =>
      have same : patch t v' u' = patch t v' u := by
        funext i
        cases hi : t i with
        | true => simp [patch, hi]
        | false => simp [patch, hi, ref.untouched i (by simp [hi])]
      rw [same]
      exact donor.transport letters u
    | false =>
      have same : patch t v' u' = patch t v u' := by
        funext i
        cases hi : t i with
        | true => simp [patch, hi, donor.untouched i (by simp [hi])]
        | false => simp [patch, hi]
      rw [same]
      have outside : Run m x (fun j => (!(t j)) = true) p u q u' := by
        simpa using ref
      simpa only [swapPatch] using outside.transport (t := fun j => !(t j)) letters v

private theorem restore (agree : ∀ i, t i = true → v i = u i) :
    patch t v u = u := by
  funext i
  cases h : t i with
  | true => simp [patch, h, agree i h]
  | false => simp [patch, h]

/-- Matching initial and final tile contents restore the entire reference
    configuration, irrespective of the intermediate writes. -/
theorem Aligned.replay (h : Aligned m t x y z p u v q u' v')
    (entry : ∀ i, t i = true → v i = u i)
    (exit : ∀ i, t i = true → v' i = u' i) :
    Run m z (fun _ => True) p u q u' := by
  simpa only [restore entry, restore exit] using h.weave

/-- A common pre-final configuration must serve the other YES completion.
    Even if the mixed word were in the support, it would already be YES.
    No correctness on an incorrect marker reply is required. -/
theorem zeroReply {P C : Type} (cut : P → C) (accept : C → Bool → Bool → Prop)
    (yes : P → Bool → Prop) (support : P → Bool → Bool)
    (exactOnWords : ∀ a b, accept (cut a) b (support a b) ↔ yes a b)
    (safe : ∀ a b, support a b = true → yes a b)
    (a mixed : P) (b : Bool) (positive : yes a b) (zero : support a b = false)
    (same : cut mixed = cut a) : yes mixed b := by
  cases h : support mixed b with
  | true => exact safe mixed b h
  | false =>
    apply (exactOnWords mixed b).mp
    rw [h, same, ← zero]
    exact (exactOnWords a b).mpr positive

#print axioms Run.transport
#print axioms Run.untouched
#print axioms Aligned.replay
#print axioms zeroReply
end RetentionCheck
