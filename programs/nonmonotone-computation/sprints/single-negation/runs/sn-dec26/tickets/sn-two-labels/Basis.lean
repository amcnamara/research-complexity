import Std

/-!
A column separates a Boolean factor on the supports from a factor on the
queries. Select actual rows preserving every nonzero column of the evaluation
matrix. Only the selected rows, never the XORs, enter a positive circuit.
-/

namespace TwoLabels
variable {α β : Type}
abbrev Col (α β : Type) := (α → Bool) × (β → Bool)

def entry (h : Col α β) (i : α) (x : β) := h.1 i && h.2 x

def ev : List (Col α β) → α → β → Bool
  | [], _, _ => false
  | h::t, i, x => entry h i x ^^ ev t i x

def cancel (h : Col α β) (p : α) (g : Col α β) : Col α β :=
  (fun i => g.1 i ^^ (h.1 i && g.1 p), g.2)

theorem elim (h : Col α β) (p : α) (t : List (Col α β)) (i : α) (x : β) :
    ev (t.map (cancel h p)) i x = (ev t i x ^^ (h.1 i && ev t p x)) := by
  induction t with
  | nil => simp [ev]
  | cons a t ih =>
    simp only [List.map_cons, ev, ih, entry, cancel]
    exact (show ∀ r b s c u v : Bool,
      (((r ^^ (b && s)) && c) ^^ (u ^^ (b && v))) =
        (((r && c) ^^ u) ^^ (b && ((s && c) ^^ v))) from by decide) _ _ _ _ _ _

theorem compress (l : List (Col α β)) :
    ∃ keep : List α, keep.length ≤ l.length ∧
      ∀ x, (∃ i, ev l i x = true) → ∃ i ∈ keep, ev l i x = true := by
  induction n : l.length generalizing l with
  | zero =>
    have h := List.eq_nil_of_length_eq_zero n
    subst l
    exact ⟨[], by simp [ev]⟩
  | succ k ih =>
    cases l with
    | nil => simp at n
    | cons h t =>
      simp only [List.length_cons, Nat.succ.injEq] at n
      by_cases pivot : ∃ p, h.1 p = true
      · obtain ⟨p, hp⟩ := pivot
        obtain ⟨s, hs, rep⟩ := ih (t.map (cancel h p)) (by simp [n])
        refine ⟨p::s, by simpa using hs, ?_⟩
        rintro x ⟨i, hi⟩
        cases he : ev (h::t) p x with
        | true => exact ⟨p, by simp, he⟩
        | false =>
          have ht : h.2 x = ev t p x := by simpa [ev, entry, hp] using he
          have agree : ∀ j, ev (t.map (cancel h p)) j x = ev (h::t) j x := by
            intro j
            rw [elim, ev, entry, ht, Bool.xor_comm]
          obtain ⟨j, hj, good⟩ := rep x ⟨i, by rwa [agree]⟩
          exact ⟨j, by simp [hj], by rwa [agree] at good⟩
      · obtain ⟨s, hs, rep⟩ := ih t n
        have hz : ∀ i, h.1 i = false := by simpa using pivot
        refine ⟨s, by omega, ?_⟩
        simpa [ev, entry, hz] using rep

def mult (h g : Col α β) : Col α β :=
  (fun i => h.1 i && g.1 i, fun x => h.2 x && g.2 x)

def quadratic : List (Col α β) → List (Col α β)
  | [] => []
  | h::t => h :: (t.map (mult h) ++ quadratic t)

def count : List (Col α β) → α → β → Nat
  | [], _, _ => 0
  | h::t, i, x => (if entry h i x then 1 else 0) + count t i x

theorem dim (l : List (Col α β)) :
    2 * (quadratic l).length = l.length * (l.length + 1) := by
  induction l with
  | nil => simp [quadratic]
  | cons h t ih =>
    simp only [quadratic, List.length_cons, List.length_append, List.length_map,
      Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_one] at *
    omega

theorem combine (h : Col α β) (t u : List (Col α β)) (i : α) (x : β) :
    ev (t.map (mult h) ++ u) i x = ((entry h i x && ev t i x) ^^ ev u i x) := by
  induction t with
  | nil => simp [ev]
  | cons g t ih =>
    simp only [List.map_cons, List.cons_append, ev, ih, mult, entry]
    exact (show ∀ a b c d r s : Bool,
      (((a && b) && (c && d)) ^^ (((a && c) && r) ^^ s)) =
      (((a && c) && ((b && d) ^^ r)) ^^ s) from by decide) _ _ _ _ _ _

theorem small (l : List (Col α β)) (i : α) (x : β) (hs : count l i x ≤ 2) :
    ev l i x = decide (count l i x = 1) ∧
    ev (quadratic l) i x = decide (count l i x ≠ 0) := by
  induction l with
  | nil => simp [ev, count, quadratic]
  | cons h t ih =>
    rw [count] at hs
    obtain ⟨a, b⟩ := ih (by omega)
    rw [count, ev, quadratic, ev, combine, a, b]
    have cases' : count t i x = 0 ∨ count t i x = 1 ∨ count t i x = 2 := by omega
    rcases cases' with ht | ht | ht <;> cases he : entry h i x <;> simp_all

/-- One row list simultaneously covers every query with at most two misses
    in every row. The retained rows are genuine even on all other queries. -/
theorem representatives (l : List (Col α β)) :
    ∃ keep : List α, 2 * keep.length ≤ l.length * (l.length + 1) + 2 ∧
    ∀ x, (∀ i, count l i x ≤ 2) → (∃ i, count l i x = 0) →
      ∃ i ∈ keep, count l i x = 0 := by
  let one : Col α β := (fun _ => true, fun _ => true)
  obtain ⟨s, len, rep⟩ := compress (one :: quadratic l)
  simp only [List.length_cons] at len
  refine ⟨s, by have := dim l; omega, ?_⟩
  rintro x hs ⟨i, hi⟩
  have ok : ∀ j, ev (one::quadratic l) j x = true ↔ count l j x = 0 := by
    intro j
    simp [ev, one, entry, (small l j x (hs j)).2]
  obtain ⟨j, hj, h⟩ := rep x ⟨i, (ok i).mpr hi⟩
  exact ⟨j, hj, (ok j).mp h⟩

/- At a fixed gate K the query x ranges over all raw words. A left
   prime i defines an entire right family as a subtype. -/
variable {P Q I J : Type} (K : P → Q → Prop) (L : I → P → Prop)
  (R : J → Q → Prop) (onL : P → β → Prop) (onR : Q → β → Prop)

def family (i : I) := {q : Q // ∀ p, L i p → K p q}
def shell (q : Q) (x : β) := ∀ j, R j q → ∃ r, R j r ∧ onR r x

theorem repair
    (sliceL : ∀ p q, K p q → ∃ i, L i p ∧ ∀ a, L i a → K a q)
    (sliceR : ∀ p q, K p q → ∃ j, R j q ∧ ∀ b, R j b → K p b)
    (labels : ∀ i, List (Col (family K L i) β))
    (sound : ∀ i (q : family K L i) x, count (labels i) q x = 0 ↔ onR q.val x)
    (gap : ∀ i p, L i p → ∀ x, onL p x → ∀ q, count (labels i) q x ≤ 2)
    (test : Q → β → Prop) (lower : ∀ q x, onR q x → test q x)
    (upper : ∀ q x, test q x → shell R onR q x) :
    ∃ keep : ∀ i, List (family K L i),
      (∀ i, 2 * (keep i).length ≤ (labels i).length * ((labels i).length + 1) + 2) ∧
      ∀ x, (∃ p q, onL p x ∧ onR q x ∧ K p q) ↔
        ∃ i, (∃ p, L i p ∧ onL p x) ∧ ∃ q ∈ keep i, test q.val x := by
  let keep := fun i => Classical.choose (representatives (labels i))
  have sels := fun i => Classical.choose_spec (representatives (labels i))
  refine ⟨keep, fun i => (sels i).1, ?_⟩
  intro x
  constructor
  · rintro ⟨p, q, hp, hq, hpq⟩
    obtain ⟨i, hi, cover⟩ := sliceL p q hpq
    let r : family K L i := ⟨q, cover⟩
    obtain ⟨s, mem, h⟩ := (sels i).2 x (gap i p hi x hp) ⟨r, (sound i r x).mpr hq⟩
    exact ⟨i, ⟨p, hi, hp⟩, s, mem, lower _ _ ((sound i s x).mp h)⟩
  · rintro ⟨i, ⟨p, hi, hp⟩, q, _, hq⟩
    obtain ⟨j, hj, cover⟩ := sliceR p q.val (q.property p hi)
    obtain ⟨s, hs, h⟩ := upper _ _ hq j hj
    exact ⟨p, s, hp, h, cover s hs⟩

#print axioms compress
#print axioms small
#print axioms representatives
#print axioms repair
end TwoLabels
