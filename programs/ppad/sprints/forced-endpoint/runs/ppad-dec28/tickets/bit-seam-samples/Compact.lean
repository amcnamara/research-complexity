import Std

/-! Quota splits in one phase and the cost of changing a completion. -/
namespace CompactWalk

-- W is the phase's initial width, F its initial preferred quota.
-- Spending s removes only preferred width from the mixed chain.
theorem split (W F s x y δ : Nat)
    (maj : W ≤ 2*F) (opp : F < W) (rem : s < F)
    (count : s+x+y+δ = W) (small : x ≤ y) (loss : δ ≤ 1) :
    (x+δ ≤ F-s ∧ x + (F-s-δ-x) + δ = F-s ∧
      F-s-δ-x+(W-F) = y ∧
      (2*(s+x+δ) ≥ W → 2*y ≤ W)) ∨
    (F-s-δ < x ∧ F-s-δ < y ∧ 2*y ≤ W ∧
      (F-s-δ)+δ = F-s ∧ x+(y-(F-s-δ)) = W-F) := by
  by_cases h : x+δ ≤ F-s
  · left; omega
  · right; omega

-- At a frozen upper reserve A, using any requested winding D requires
-- changing a total of at most b units in the new positive allocation.
theorem lowReserve (a b D : Int) (ha : a = (b+1)/2) (hb : 0 ≤ b)
    (lo : -(b/2) ≤ D) (hi : D ≤ (b+1)/2) :
    0 ≤ a-D ∧ a-D ≤ b ∧ a + (a-D) ≤ 2*b := by omega

theorem highReserve (a b D : Int) (ha : a = b/2) (hb : 0 ≤ b)
    (lo : -(b/2) ≤ D) (hi : D ≤ (b+1)/2) :
    0 ≤ a+D ∧ a+D ≤ b ∧ a + (a+D) ≤ 2*b := by omega

-- A change in a gap's first quota changes its sum by three times the
-- change. Whichever sign was preferred, the defect has this bound.
theorem defect (s p q w a c : Nat) (count : 3*w+p+q = 2*s)
    (cfit : c ≤ w) :
    let raw := -(s:Int) + p + 3*(c:Int)
    (a = w → (s:Int)-raw ≤ q+3*((a-c:Nat):Int)) ∧
    (a = 0 → (s:Int)+raw ≤ p+3*((c-a:Nat):Int)) := by
  dsimp
  omega

-- A simple variation bound for a word over {-1,0,1}.
-- Compare with the constant word of slope +1 (negate for slope -1).
def changes : List Int → Nat
  | [] => 0
  | [_] => 0
  | x :: y :: rest => (if x = y then 0 else 1) + changes (y :: rest)

theorem runs (l : List Int) (h : ∀ x ∈ l, x ≤ 1) :
    (changes l : Int) ≤ 2*((l.length:Int) - l.sum) := by
  cases l with
  | nil => simp [changes]
  | cons x l =>
    have hx := h x (by simp)
    have tail : ∀ y ∈ l, y ≤ 1 := fun y hy => h y (by simp [hy])
    -- Strengthen by charging the first position only once.
    suffices aux : ∀ u : List Int, (∀ a ∈ u, a ≤ 1) →
        ∀ a : Int, a ≤ 1 → (changes (a::u) : Int) ≤
          1-a+2*((u.length:Int)-u.sum) by
      have hh := aux l tail x hx
      simp only [List.length_cons, Int.natCast_succ, List.sum_cons]
      omega
    intro u
    induction u with
    | nil =>
      intro _ a ha
      simp [changes]
      omega
    | cons y rest ind =>
      intro hs a ha
      have hy := hs y (by simp)
      have he := ind (fun b hb => hs b (by simp [hb])) y hy
      rw [changes, List.length_cons, Int.natCast_succ, List.sum_cons]
      split <;> omega

#print axioms split
#print axioms lowReserve
#print axioms highReserve
#print axioms defect
#print axioms runs
end CompactWalk
