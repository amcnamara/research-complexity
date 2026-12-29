import Digits
import Rounded
import Mathlib.Tactic.Positivity

namespace EvenWinding

set_option maxHeartbeats 1200000

/-- The bit at m of the sum using the half-scale signed digit function. -/
def carry (m B W : ℤ) : ℕ :=
  (((B+2*Winding.H ((W+m)/2))/m)%2).toNat

lemma recover {m B W v k : ℤ} (n : ℕ) (scale : m = 2^(n+1))
    (shift : (W+m)/2 = v + m*k) :
    carry m B W = (((B+2*Winding.H v)/m)%2).toNat := by
  obtain ⟨r,hr⟩ := Winding.shift (n+1) v k
  rw [← scale, ← shift] at hr
  have hm : m ≠ 0 := by rw [scale]; positivity
  unfold carry
  rw [hr, show B+2*(Winding.H v+m*r) = B+2*Winding.H v + (2*r)*m by ring,
      Int.add_mul_ediv_right _ _ hm]
  congr 1
  omega

lemma readBit {m x : ℤ} (hm : 0 < m) (j : ℤ) (lo : j*m ≤ x)
    (hi : x < j*m+m) : ((x/m)%2).toNat = (j%2).toNat := by
  have e : x/m = j := by
    calc x/m = (x-j*m+j*m)/m := by rw [sub_add_cancel]
         _ = j := by
           rw [Int.add_mul_ediv_right _ _ (by omega : m ≠ 0),
               Int.ediv_eq_zero_of_lt (by omega) (by omega), zero_add]
  rw [e]

/-- The two inner quotients with one extra unit allowed in the rounded margin. -/
theorem right {m B F W : ℤ} (n : ℕ) (scale : m = 2^(n+1)) (even : W%2 = 0)
    (pos : 0 < m) (nf : 0 ≤ F) (side : W ≤ B+4*m)
    (mr : B+F+12*m ≤ 3*W+2) (hi : W < 5*m) :
    (m ≤ F → carry m B W = 1) ∧ (2*m ≤ B → carry m B W = 0) := by
  have me : m%2 = 0 := by rw [scale, pow_succ]; omega
  let v := (W-5*m)/2
  rw [recover (v := v) (k := 3) n scale (by unfold v; omega)]
  have h := Winding.size v
  have e : 2*v = W-5*m := by unfold v; omega
  constructor
  · intro f
    exact readBit pos 1 (by omega) (by omega)
  · intro b
    exact readBit pos 2 (by omega) (by omega)

theorem left {m B F W : ℤ} (n : ℕ) (scale : m = 2^(n+1)) (even : W%2 = 0)
    (pos : 0 < m) (nb : 0 ≤ B)
    (ml : B+F+3*W+1 ≤ 12*m) (edge : B ≤ 2*F+1)
    (lo : 3*m ≤ W) :
    (m ≤ B → carry m B W = 1) ∧ (2*m ≤ F → carry m B W = 0) := by
  have me : m%2 = 0 := by rw [scale, pow_succ]; omega
  let v := (W-3*m)/2
  rw [recover (v := v) (k := 2) n scale (by unfold v; omega)]
  have h := Winding.size v
  have e : 2*v = W-3*m := by unfold v; omega
  constructor
  · intro b
    exact readBit pos 1 (by omega) (by omega)
  · intro f
    exact readBit pos 0 (by omega) (by omega)

/-- The inequalities surviving simultaneous rounding of all three inputs. -/
def Good (m B F W : ℕ) : Prop :=
  B+F < 3*m ∧ W ≤ B+4*m ∧ 4*m ≤ W+F+1 ∧
  (4*m ≤ W → B+F+12*m ≤ 3*W+2 ∧ F ≤ 2*B+1) ∧
  (W < 4*m → B+F+3*W+1 ≤ 12*m ∧ B ≤ 2*F+1)

lemma cuts {m : ℕ} (hm : 0 < m) (x : ℕ) :
    (1 ≤ x/m ↔ m ≤ x) ∧ (2 ≤ x/m ↔ 2*m ≤ x) ∧ (3 ≤ x/m ↔ 3*m ≤ x) ∧
    (4 ≤ x/m ↔ 4*m ≤ x) ∧ (5 ≤ x/m ↔ 5*m ≤ x) ∧
    (6 ≤ x/m ↔ 6*m ≤ x) ∧ (7 ≤ x/m ↔ 7*m ≤ x) := by
  simp only [Nat.le_div_iff_mul_le hm, one_mul, and_self]

def plain (m B F W : ℕ) :=
  Winding.formula (B/m) (F/m) (W/m-1) (carry m B W)

theorem plain_ok {m B F W : ℕ} (n : ℕ) (scale : m = 2^(n+1))
    (even : W%2 = 0) (g : Good m B F W) :
    plain m B F W = if 4*m ≤ W then 1 else 0 := by
  obtain ⟨pop, br, fl, mr, ml⟩ := g
  have hm : 0 < m := by rw [scale]; positivity
  have mi : (0:ℤ) < m := by omega
  have eq : (m:ℤ) = 2^(n+1) := by exact_mod_cast scale
  have ev : (W:ℤ)%2 = 0 := by omega
  have b1 := (cuts hm B).1
  have b2 := (cuts hm B).2.1
  have b3 := (cuts hm B).2.2.1
  have f1 := (cuts hm F).1
  have f2 := (cuts hm F).2.1
  have f3 := (cuts hm F).2.2.1
  obtain ⟨w1,w2,w3,w4,w5,w6,w7⟩ := cuts hm W
  have bu : B/m < 3 := by omega
  have fu : F/m < 3 := by omega
  have wu : W/m-1 < 6 := by omega
  let u := carry m B W
  have uu : u < 2 := by unfold u carry; omega
  have rc : W/m-1=3 → (F/m=1 → u=1) ∧ (B/m=2 → u=0) := by
    intro hw
    obtain ⟨marg, _⟩ := mr (by omega)
    obtain ⟨r,s⟩ := right (B := B) (F := F) n eq ev mi (by omega) (by omega)
      (by omega) (by omega)
    exact ⟨fun _ => r (by omega),fun _ => s (by omega)⟩
  have lc : W/m-1=2 → (B/m=1 → u=1) ∧ (F/m=2 → u=0) := by
    intro hw
    obtain ⟨marg, edge⟩ := ml (by omega)
    obtain ⟨r,s⟩ := left (B := B) (F := F) n eq ev mi (by omega) (by omega)
      (by omega) (by omega)
    exact ⟨fun _ => r (by omega),fun _ => s (by omega)⟩
  have bl : B/m=0 ∨ 1 ≤ B/m := Nat.eq_zero_or_pos _
  have fl' : F/m=0 ∨ 1 ≤ F/m := Nat.eq_zero_or_pos _
  have ad : Winding.admissible (B/m) (F/m) (W/m-1) u := by
    unfold Winding.admissible
    refine ⟨?_, ?_, ?_, ?_, ?_, fun e => (rc e).1, fun e => (rc e).2,
      fun e => (lc e).1, fun e => (lc e).2⟩ <;> omega
  have val := Winding.table ⟨_,bu⟩ ⟨_,fu⟩ ⟨_,wu⟩ ⟨_,uu⟩ ad
  change plain m B F W = (if W/m-1 ≥ 3 then 1 else 0) at val
  exact val.trans (if_congr (by omega) rfl rfl)

def select (m B F W : ℕ) :=
  if W%2 = 0 then plain m B F W else 1 - plain m F B (8*m-1-W)

theorem select_ok {m B F W : ℕ} (n : ℕ) (scale : m = 2^(n+1))
    (g : Good m B F W) :
    select m B F W = if 4*m ≤ W then 1 else 0 := by
  unfold select
  split
  · exact plain_ok n scale (by assumption) g
  · unfold Good at g
    have r : Good m F B (8*m-1-W) := by
      unfold Good
      refine ⟨?_,?_,?_,?_,?_⟩ <;> omega
    rw [plain_ok n scale (by omega) r]
    split_ifs <;> omega

/-- Reflection commutes with rounding even at a whole block. -/
lemma reflection {h r k : ℕ} (hp : 0 < h) (len : r < k*h) :
    (k*h-1-r)/h = k-1-r/h := by
  obtain ⟨rl,ru⟩ := RoundedTest.bounds hp r
  have e := (Nat.div_lt_iff_lt_mul hp).mpr len
  have u : (k-1-r/h)*h + h + (r/h)*h = k*h := by
    rw [← Nat.succ_mul, ← Nat.add_mul, show (k-1-r/h).succ+r/h = k by omega]
  apply Nat.div_eq_of_lt_le
  · omega
  · rw [Nat.add_mul, one_mul]
    omega

lemma block {m X Y R : ℕ} (n : ℕ) (scale : m = 2^(n+1))
    (pop : X+Y < 3*m) (win : R ≤ X) (sum : X+Y ≤ 3*R+2) (edge : Y ≤ 2*X+1) :
    select m X Y (R+4*m) = 1 ∧ select m Y X (4*m-1-R) = 0 := by
  have g : Good m X Y (R+4*m) := by
    unfold Good
    refine ⟨?_,?_,?_,?_,?_⟩ <;> omega
  have g' : Good m Y X (4*m-1-R) := by
    unfold Good
    refine ⟨?_,?_,?_,?_,?_⟩ <;> omega
  rw [select_ok n scale g, select_ok n scale g', if_pos (by omega), if_neg (by omega)]
  exact ⟨rfl,rfl⟩

/-- x is the opposing negative count, y the other, and r the winning excess.
    The two orders of the counts represent the two signs of the answer. -/
theorem both {m h x y r : ℕ} (n : ℕ) (scale : m = 2^(n+1))
    (hp : 0 < h) (population : x+y+1 ≤ 3*m*h)
    (side : r ≤ x) (margin : x+y ≤ 3*r+1) :
    select m (x/h) (y/h) ((4*m*h+r)/h) = 1 ∧
    select m (y/h) (x/h) ((4*m*h-1-r)/h) = 0 := by
  obtain ⟨pop, win, sum, edge⟩ := RoundedTest.inclusive hp population side margin
  have len : r < 4*m*h := by
    rw [mul_assoc]
    rw [mul_assoc 3] at population
    omega
  rw [reflection hp len, Nat.add_comm (4*m*h), Nat.add_mul_div_right _ _ hp]
  exact block n scale pop win sum edge

#print axioms right
#print axioms left
#print axioms plain_ok
#print axioms select_ok
#print axioms both
end EvenWinding
