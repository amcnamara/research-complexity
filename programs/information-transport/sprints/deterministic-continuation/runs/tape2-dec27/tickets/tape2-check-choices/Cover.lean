import Std

/-!
A finite counting step for paired choices. A violation may be witnessed by
an arbitrary row, computation and cut. Only short local descriptions are
enumerated. The same description may occur in more than one selected place.
-/
namespace ChoiceCheck

variable {U C D W : Type}

private theorem subsetLength [DecidableEq U] (xs ys : List U)
    (nd : xs.Nodup) (sub : xs ⊆ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    obtain ⟨fresh, rest⟩ := List.nodup_cons.mp nd
    have hx : x ∈ ys := sub (by simp)
    have sm : xs ⊆ ys.erase x := by
      intro y hy
      have ne : y ≠ x := by
        intro eq
        exact fresh (eq ▸ hy)
      exact (List.mem_erase_of_ne ne).mpr (sub (by simp [hy]))
    have small := ih (ys.erase x) rest sm
    rw [List.length_erase_of_mem hx] at small
    have pos := List.length_pos_of_mem hx
    simp only [List.length_cons]
    omega

private theorem volume (xs : List C) (f : C → List D) (bound : Nat)
    (le : ∀ c ∈ xs, (f c).length ≤ bound) :
    (xs.flatMap f).length ≤ xs.length * bound := by
  induction xs with
  | nil => simp
  | cons c cs ih =>
    have h := ih (by intro i hi; exact le i (by simp [hi]))
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.succ_mul, Nat.add_comm]
    exact Nat.add_le_add h (le c (by simp))

def combinations (menu : C → List D) : List C → Nat
  | [] => 1
  | c :: cs => combinations menu cs * (menu c).length

private theorem many (menu : C → List D) (cs : List C) (p : Nat)
    (large : ∀ c ∈ cs, p ≤ (menu c).length) :
    p ^ cs.length ≤ combinations menu cs := by
  induction cs with
  | nil => simp [combinations]
  | cons c cs ih =>
    rw [List.length_cons, Nat.pow_succ, combinations]
    exact Nat.mul_le_mul (ih (by intro i hi; exact large i (by simp [hi])))
      (large c (by simp))

/-- Application supplies the product bound by sound splicing, sufficiently
many cheap regions per violation, and a bound on each fixed projection fiber.
The type W of witnesses need not even be finite. -/
theorem adaptiveBound [DecidableEq U] (bad : List U) (nd : bad.Nodup)
    (violates : U → W → Prop) (witness : ∀ u ∈ bad, ∃ w, violates u w)
    (codes : List C) (menu : C → List D) (fiber : C → D → List U)
    (p f catalogue : Nat)
    (size : ∀ c ∈ codes, ∀ d ∈ menu c, (fiber c d).length ≤ f)
    (account : ∀ u w, violates u w → ∃ cs : List C, cs ⊆ codes ∧
      catalogue < p ^ cs.length ∧ combinations menu cs ≤ catalogue ∧
      ∀ c ∈ cs, ∃ d ∈ menu c, u ∈ fiber c d) :
    bad.length ≤ codes.length * (p * f) := by
  let cover := fun c => if (menu c).length < p then (menu c).flatMap (fiber c) else []
  have bound : ∀ c ∈ codes, (cover c).length ≤ p * f := by
    intro c hc
    dsimp [cover]
    split
    · rename_i h
      exact Nat.le_trans (volume (menu c) (fiber c) f (size c hc))
        (Nat.mul_le_mul_right f (Nat.le_of_lt h))
    · exact Nat.zero_le _
  refine Nat.le_trans (subsetLength bad (codes.flatMap cover) nd ?_)
    (volume codes cover (p * f) bound)
  intro u hu
  obtain ⟨w, hw⟩ := witness u hu
  obtain ⟨cs, inc, more, limit, actual⟩ := account u w hw
  apply List.mem_flatMap.mpr
  by_cases found : ∃ c ∈ cs, (menu c).length < p
  · obtain ⟨c, hc, small⟩ := found
    refine ⟨c, inc hc, ?_⟩
    simp only [cover, if_pos small]
    exact List.mem_flatMap.mpr (actual c hc)
  · have large : ∀ c ∈ cs, p ≤ (menu c).length := by
      intro c hc
      exact Nat.le_of_not_gt (fun h => found ⟨c, hc, h⟩)
    exact False.elim ((Nat.not_lt_of_le (Nat.le_trans (many menu cs p large) limit)) more)

#print axioms adaptiveBound
end ChoiceCheck
