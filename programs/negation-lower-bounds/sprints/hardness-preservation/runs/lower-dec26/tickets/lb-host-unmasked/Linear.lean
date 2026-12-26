import Std

/-! Local linear reconstruction from a family of count equations. -/
namespace Unmasked.Linear

variable {I X : Type}

def total (f : I → X → Int) (l : List I) : X → Int :=
  fun x => (l.map (fun i => f i x)).sum

/-- B is closure under linear operations from the accessible totals
and outside coordinates. Isolation applies to any nonempty subset of U. -/
theorem reconstruct (f : I → X → Int) (U : I → Prop) (B : (X → Int) → Prop)
    (zero : B (fun _ => 0))
    (add : ∀ a b, B a → B b → B (fun x => a x + b x))
    (sub : ∀ a b, B a → B b → B (fun x => a x - b x))
    (outside : ∀ i, ¬ U i → B (f i))
    (isolate : ∀ S : I → Prop, (∀ i, S i → U i) → (∃ i, S i) →
      ∃ i rest, S i ∧ (∀ j ∈ rest, ¬ S j) ∧ B (total f (i :: rest))) :
    ∀ i, B (f i) := by
  classical
  intro i
  apply Classical.byContradiction
  intro missing
  let S : I → Prop := fun j => ¬ B (f j)
  have subU : ∀ j, S j → U j := by
    intro j hj
    apply Classical.byContradiction
    intro h
    exact hj (outside j h)
  obtain ⟨j, rest, bad, other, cell⟩ := isolate S subU ⟨i, missing⟩
  have known (l : List I) (clear : ∀ u ∈ l, ¬ S u) : B (total f l) := by
    induction l with
    | nil => exact zero
    | cons a l ih =>
      have h : B (f a) := Classical.byContradiction (clear a (by simp))
      exact add _ _ h (ih (fun u hu => clear u (List.mem_cons_of_mem _ hu)))
  have e : (fun x => total f (j :: rest) x - total f rest x) = f j := by
    funext x
    simp [total]
  exact bad (e ▸ sub _ _ cell (known rest other))

theorem color {q cap common left right d : Nat}
    (x : common + left = q) (y : common + right = q)
    (both : common + left + right ≤ cap) (slack : cap ≤ q + d) :
    left ≤ d ∧ right ≤ d := by omega

theorem exactTotal {a q m : Nat}
    (aSmall : a < m) (qSmall : q < m) (test : a % m = q % m) : a = q := by
  rwa [Nat.mod_eq_of_lt aSmall, Nat.mod_eq_of_lt qSmall] at test

/-- Each credited query uses only one subset of a tight cell. -/
theorem tight {q size omitted : Nat} (sat : size = q)
    (candidate : q + omitted = size) : omitted = 0 := by omega

#print axioms reconstruct
#print axioms color
#print axioms exactTotal
#print axioms tight
end Unmasked.Linear
