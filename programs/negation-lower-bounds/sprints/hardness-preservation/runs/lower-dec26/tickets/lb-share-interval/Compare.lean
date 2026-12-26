import Std

namespace PositiveCompare

def weight : List Bool → Nat
  | [] => 0
  | true :: t => weight t + 1
  | false :: t => weight t

/-- Coordinatewise comparison, requiring equal lengths. -/
def contained : List Bool → List Bool → Prop
  | [], [] => True
  | x :: xs, y :: ys => (x = true → y = true) ∧ contained xs ys
  | _, _ => False

/-- Read comparison against a hardwired word as one positive gate per bit.
The first bit is the most significant. -/
def wins : List Bool → List Bool → Prop
  | [], [] => True
  | x :: xs, true :: bs => x = true ∧ wins xs bs
  | x :: xs, false :: bs => x = true ∨ wins xs bs
  | _, _ => False

theorem self (t : List Bool) : contained t t := by
  induction t with
  | nil => trivial
  | cons x xs ih => exact ⟨id, ih⟩

theorem trim (t : List Bool) (k : Nat) (hk : k ≤ weight t) :
    ∃ s, contained s t ∧ weight s = k := by
  induction t with
  | nil =>
    exact ⟨[], trivial, Nat.eq_zero_of_le_zero hk |>.symm⟩
  | cons x xs ih =>
    by_cases small : k ≤ weight xs
    · obtain ⟨s, sub, hs⟩ := ih small
      exact ⟨false :: s, ⟨by simp, sub⟩, hs⟩
    · cases x with
      | false => exact (small hk).elim
      | true =>
        change k ≤ weight xs + 1 at hk
        exact ⟨true :: xs, self _, show weight xs + 1 = k by omega⟩

theorem up {s t b : List Bool} (h : contained s t) :
    weight s ≤ weight t ∧ (wins s b → wins t b) := by
  induction s generalizing t b with
  | nil =>
    cases t with
    | nil => exact ⟨Nat.le_refl _, id⟩
    | cons => exact False.elim h
  | cons x xs ih =>
    cases t with
    | nil => exact False.elim h
    | cons y ys =>
      obtain ⟨head, tail⟩ := (show (x = true → y = true) ∧ contained xs ys from h)
      constructor
      · have hw := (ih (b := []) tail).1
        cases x <;> cases y
        · exact hw
        · exact Nat.le_succ_of_le hw
        · exact False.elim (Bool.false_ne_true (head rfl))
        · exact Nat.succ_le_succ hw
      · cases b with
        | nil => exact id
        | cons z zs =>
          have step := (ih (b := zs) tail).2
          cases z
          · exact Or.imp head step
          · exact And.imp head step

theorem reduce {t b : List Bool} (lengths : t.length = b.length) (hw : weight b ≤ weight t) (cmp : wins t b) :
    ∃ s, contained s t ∧ weight s = weight b ∧ wins s b := by
  induction t generalizing b with
  | nil =>
    cases b with
    | nil => exact ⟨[], trivial, rfl, trivial⟩
    | cons => exact False.elim cmp
  | cons x xs ih =>
    cases b with
    | nil => exact False.elim cmp
    | cons bit bs =>
      cases bit with
      | true =>
        obtain ⟨hx, ht⟩ := (show x = true ∧ wins xs bs from cmp)
        subst x
        obtain ⟨s, h, hs, hc⟩ := ih (b := bs) (Nat.succ.inj lengths) (Nat.le_of_succ_le_succ hw) ht
        exact ⟨true :: s, ⟨id, h⟩, congrArg Nat.succ hs, ⟨rfl, hc⟩⟩
      | false =>
        cases x with
        | false =>
          have ht : wins xs bs := (show false = true ∨ wins xs bs from cmp).resolve_left
            (by decide)
          obtain ⟨s, h, hs, hc⟩ := ih (b := bs) (Nat.succ.inj lengths) hw ht
          exact ⟨false :: s, ⟨id, h⟩, hs, Or.inr hc⟩
        | true =>
          change weight bs ≤ weight xs + 1 at hw
          by_cases zero : weight bs = 0
          · have empty : ∃ s, contained s xs ∧ weight s = weight bs ∧ wins s bs := by
              have winzero (s a : List Bool) (e : weight a = 0) (len : s.length = a.length) :
                  wins s a := by
                induction s generalizing a with
                | nil => cases a <;> simp_all [wins]
                | cons x xs recStep =>
                  cases a with
                  | nil => simp at len
                  | cons d ds =>
                    cases d with
                    | true => simp [weight] at e
                    | false => exact Or.inr (recStep ds e (Nat.succ.inj len))
              have size : xs.length = bs.length := Nat.succ.inj lengths
              exact ih (b := bs) size (by omega) (winzero _ _ zero size)
            obtain ⟨s, h, hs, hc⟩ := empty
            exact ⟨false :: s, ⟨by simp, h⟩, hs, Or.inr hc⟩
          · obtain ⟨s, h, hs⟩ := trim xs (weight bs - 1) (by omega)
            exact ⟨true :: s, ⟨id, h⟩, show weight s + 1 = weight bs by omega, Or.inl rfl⟩

theorem comparator (t b : List Bool) (lengths : t.length = b.length) :
    (weight b ≤ weight t ∧ wins t b) ↔
      ∃ s, contained s t ∧ weight s = weight b ∧ wins s b := by
  constructor
  · exact fun h => reduce lengths h.1 h.2
  · rintro ⟨s, h, hs, hc⟩
    obtain ⟨hw, hc'⟩ := up (b := b) h
    exact ⟨hs ▸ hw, hc' hc⟩

#print axioms comparator

end PositiveCompare
