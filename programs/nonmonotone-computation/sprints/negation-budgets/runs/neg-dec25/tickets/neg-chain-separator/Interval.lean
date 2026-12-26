import Std

/-! Positive computations on ordered endpoints.
The order and address hypotheses are arguments, independent of probabilities.
Unfolding to formulas here describes evaluation only, never a gate count. -/
namespace SeparatorInterval

variable {I : Type}

inductive Expr (I : Type) where
  | bit : I → Expr I
  | meet : Expr I → Expr I → Expr I
  | join : Expr I → Expr I → Expr I

def val (x : I → Bool) : Expr I → Bool
  | .bit i => x i
  | .meet p q => val x p && val x q
  | .join p q => val x p || val x q

def shifted (u l : Bool) (t : Bool) := u || (l && t)

theorem shift (x : I → Bool) (u l : Bool) (e : Expr I) :
    val (fun i => shifted u l (x i)) e = shifted u l (val x e) := by
  induction e with
  | bit _ => rfl
  | meet p q hp hq =>
    simp only [val, hp, hq]
    cases u <;> cases l <;> simp [shifted]
  | join p q hp hq =>
    simp only [val, hp, hq]
    cases u <;> cases l <;> simp [shifted]

def sideA (u l w z : Bool) := u || (l && w && z)
def sideB (u l w z : Bool) := u || (l && (w || z))

theorem masked (x : I → Bool) (u l w : Bool) (e : Expr I) :
    val (fun i => sideA u l w (x i)) e = sideA u l w (val x e) ∧
    val (fun i => sideB u l w (x i)) e = sideB u l w (val x e) := by
  constructor
  · exact shift x u (l && w) e
  · have h : ∀ t, sideB u l w t = shifted (u || (l && w)) l t := by
      intro t
      cases u <;> cases l <;> cases w <;> cases t <;> rfl
    simp only [h]
    exact shift x _ _ e

theorem select (u l w z : Bool) :
    (sideA u l w z || (sideB u l w z && !w)) = shifted u l z := by
  cases u <;> cases l <;> cases w <;> cases z <;> rfl

/-- Ordered endpoints, forced open or closed under a good prescription.
When the intermediate index changed, the replacement term returns the
lower subfunction on the active interval. -/
theorem projected (u₀ u₁ l₀ l₁ w₀ w₁ z₀ z₁ j : Bool)
    (hu : u₀ ≤ u₁) (hl : l₀ ≤ l₁) (hw : w₀ ≤ w₁) (hz : z₀ ≤ z₁)
    (good : u₁ = false → l₀ = true → (w₀ = false ∧ w₁ = true) ∨ j = z₀) :
    (sideA u₀ l₀ w₀ z₀ ≤ sideA u₁ l₀ w₀ j ∧
     sideA u₁ l₀ w₀ j ≤ sideA u₁ l₁ w₁ z₁) ∧
    (sideB u₀ l₀ w₀ z₀ ≤ sideB u₁ l₀ w₁ j ∧
     sideB u₁ l₀ w₁ j ≤ sideB u₁ l₁ w₁ z₁) := by
  unfold sideA sideB
  cases u₁ <;> cases l₀ <;> cases w₀ <;> cases w₁ <;>
    revert hu hl hw hz good <;> decide +revert

theorem flip (low mid high : Bool) (a : low ≤ mid) (b : mid ≤ high) :
    (!high) ≤ (!mid) ∧ (!mid) ≤ (!low) := by
  revert a b
  decide +revert

/-- Address agreement on an active interval. -/
theorem sameAddress (r s : I → Bool → Bool)
    (occ : ∀ i, r i false = true ∨ r i true = true)
    (free : ∀ i, s i false = false ∨ s i true = false)
    (ord : ∀ i b, r i b ≤ s i b) :
    r = s := by
  funext i b
  have hf := ord i false
  have ht := ord i true
  have ha := free i
  have hb := occ i
  cases b <;>
    cases h₁ : r i false <;> cases h₂ : r i true <;>
    cases h₃ : s i false <;> cases h₄ : s i true <;>
    simp_all [show ¬(true ≤ false) by decide]

theorem ordered (x y : I → Bool) (ord : ∀ i, x i ≤ y i) (e : Expr I) :
    val x e ≤ val y e := by
  induction e with
  | bit i => exact ord i
  | meet p q hp hq =>
    simp only [val]
    generalize val x p = a, val y p = b, val x q = c, val y q = d at *
    revert hp hq
    decide +revert
  | join p q hp hq =>
    simp only [val]
    generalize val x p = a, val y p = b, val x q = c, val y q = d at *
    revert hp hq
    decide +revert

theorem recover (lo mid hi : I → Bool) (e : Expr I) (answer : Bool)
    (a : ∀ i, lo i ≤ mid i) (b : ∀ i, mid i ≤ hi i)
    (pass : answer = true → val lo e = true)
    (fail : answer = false → val hi e = false) :
    val mid e = answer := by
  have h := ordered lo mid a e
  have k := ordered mid hi b e
  cases answer <;> cases hp : val mid e <;> simp_all [show ¬(true ≤ false) by decide]

theorem repair (x y z : Bool) (xy : x ≤ y) :
    (y && z || (!x && (x || z))) = z := by
  revert xy
  decide +revert

#print axioms masked
#print axioms select
#print axioms projected
#print axioms flip
#print axioms sameAddress
#print axioms recover
#print axioms repair

end SeparatorInterval
