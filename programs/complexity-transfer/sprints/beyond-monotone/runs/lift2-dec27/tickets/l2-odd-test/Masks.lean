import Std.Tactic

/-!
The weight-band recurrence in masks.md, in reverse position order.
The color covering and linear algebra are hypotheses. Positions need not
be distinct, and the result does not use a distribution or code estimates.
-/

namespace OddTest

variable {α ι : Type}

def count (onBit : α → Bool) : List α → Nat
  | [] => 0
  | a :: l => count onBit l + if onBit a then 1 else 0

def value (lab : α → ι → Bool) (onBit : α → Bool) : List α → ι → Bool
  | [] => fun _ => false
  | a :: l => fun i =>
      if onBit a then (value lab onBit l i ^^ lab a i) else value lab onBit l i

def toggled (c d : ι → Bool) : ι → Bool := fun i => c i ^^ d i

def table (lab : α → ι → Bool) (onBit : α → Bool)
    (band : Nat → Nat → Prop) : List α → Nat → (ι → Bool) → Prop
  | [], u, c => u = 0 ∧ ∀ i, c i = false
  | a :: l, u, c =>
    band (l.length + 1) u ∧
      (table lab onBit band l u c ∨
      (onBit a = true ∧ 0 < u ∧ table lab onBit band l (u-1) (toggled c (lab a))))

def stays (onBit : α → Bool) (band : Nat → Nat → Prop) : List α → Prop
  | [] => True
  | a :: l => band (l.length + 1) (count onBit (a :: l)) ∧ stays onBit band l

theorem allSelected (lab : α → ι → Bool) (onBit : α → Bool)
    (band : Nat → Nat → Prop) (l : List α) (ok : stays onBit band l) :
    table lab onBit band l (count onBit l) (value lab onBit l) := by
  induction l with
  | nil => exact ⟨rfl, fun _ => rfl⟩
  | cons a l ih =>
    obtain ⟨ha, hl⟩ := ok
    refine ⟨ha, ?_⟩
    cases e : onBit a with
    | false => left; simpa [count, value, e] using ih hl
    | true =>
      right
      refine ⟨rfl, by simp [count, e], ?_⟩
      have ht : toggled (value lab onBit (a :: l)) (lab a) = value lab onBit l := by
        funext i
        simp only [toggled, value, e, if_true]
        cases value lab onBit l i <;> cases lab a i <;> rfl
      rw [ht]
      simpa [count, e] using ih hl

/-- The omitted enabled positions account for every discrepancy from c. -/
theorem omissions (lab : α → ι → Bool) (onBit : α → Bool)
    (band : Nat → Nat → Prop) (l : List α) (u : Nat) (c : ι → Bool)
    (accept : table lab onBit band l u c) :
    ∃ ds : List α, ds.length + u = count onBit l ∧
      (∀ a ∈ ds, a ∈ l ∧ onBit a = true) ∧
      ∀ i, (∀ a ∈ ds, lab a i = false) → value lab onBit l i = c i := by
  induction l generalizing u c with
  | nil =>
    obtain ⟨rfl, hc⟩ := accept
    exact ⟨[], rfl, by simp, fun i _ => (hc i).symm⟩
  | cons a l ih =>
    obtain ⟨_, skip | ⟨ha, hu, take⟩⟩ := accept
    · obtain ⟨ds, hn, hm, hv⟩ := ih u c skip
      cases e : onBit a with
      | false =>
        refine ⟨ds, by simpa [count, e] using hn, ?_, ?_⟩
        · exact fun x hx => ⟨List.mem_cons_of_mem _ (hm x hx).1, (hm x hx).2⟩
        · intro i hi
          simpa [value, e] using hv i hi
      | true =>
        refine ⟨a :: ds, ?_, ?_, ?_⟩
        · simp [count, e]
          omega
        · intro x hx
          rcases List.mem_cons.mp hx with rfl | h
          · exact ⟨by simp, e⟩
          · exact ⟨List.mem_cons_of_mem _ (hm x h).1, (hm x h).2⟩
        · intro i hi
          have hz := hi a (by simp)
          have h := hv i (fun x hx => hi x (List.mem_cons_of_mem _ hx))
          simp [value, e, hz, h]
    · obtain ⟨ds, hn, hm, hv⟩ := ih (u-1) (toggled c (lab a)) take
      refine ⟨ds, ?_, ?_, ?_⟩
      · simp [count, ha]
        omega
      · exact fun x hx => ⟨List.mem_cons_of_mem _ (hm x hx).1, (hm x hx).2⟩
      · intro i hi
        simp only [value, ha, if_true, hv i hi, toggled]
        cases c i <;> cases lab a i <;> rfl

theorem exclude (lab : α → ι → Bool) (onBit : α → Bool)
    (band : Nat → Nat → Prop) (l : List α) (u g : Nat) (c : ι → Bool)
    (size : count onBit l = u + g)
    (cover : ∀ ds : List α, ds.length = g → (∀ a ∈ ds, a ∈ l ∧ onBit a = true) →
      ∃ i, ∀ a ∈ ds, lab a i = false)
    (opposite : ∀ i, value lab onBit l i ≠ c i) :
    ¬ table lab onBit band l u c := by
  intro accept
  obtain ⟨ds, hn, hm, hv⟩ := omissions lab onBit band l u c accept
  obtain ⟨i, h⟩ := cover ds (by omega) hm
  exact opposite i (hv i h)

#print axioms allSelected
#print axioms omissions
#print axioms exclude

end OddTest
