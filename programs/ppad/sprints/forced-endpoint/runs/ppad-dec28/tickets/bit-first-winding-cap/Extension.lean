import Transition

namespace FirstCap

open EvenWinding

set_option maxHeartbeats 1600000

theorem positive {m b f w : ℤ} (n : ℕ) (e : m = 2^n)
    (nf : 0 ≤ f) (cap : b+f+2 ≤ 3*m) (side : w ≤ b+4*m)
    (margin : b+f+12*m ≤ 3*w+2) (hi : w < 5*m) (region : m ≤ f ∨ 2*m ≤ b) :
    hits n b w = if b < m then 0 else 1 := by
  have hm : 0 < m := by rw [e]; positivity
  split
  · have h := periodic n b (w-5*m) 0 5
    rw [← e, mul_zero, add_zero, show w-5*m+m*5=w by ring] at h
    rw [h]
    apply above <;> try rw [← e]
    all_goals omega
  · by_cases high : b ≥ 2*m
    · have h := periodic n (b-2*m) (w-5*m) 2 5
      rw [← e, show b-2*m+m*2=b by ring, show w-5*m+m*5=w by ring] at h
      rw [h]
      apply once <;> try rw [← e]
      all_goals omega
    · have h := periodic n (b-m) (w-5*m) 1 5
      rw [← e, mul_one, sub_add_cancel, show w-5*m+m*5=w by ring] at h
      rw [h]
      apply once <;> try rw [← e]
      all_goals omega

theorem negative {m b f w : ℤ} (n : ℕ) (e : m = 2^n)
    (nb : 0 ≤ b) (lo : 3*m ≤ w) (margin : b+f+3*w+1 ≤ 12*m)
    (side : b ≤ 2*f+1) (region : m ≤ b ∨ 2*m ≤ f) :
    hits n b w = 0 := by
  by_cases high : b ≥ m
  · have h := periodic n (b-m) (w-3*m) 1 3
    rw [← e, mul_one, sub_add_cancel, show w-3*m+m*3=w by ring] at h
    rw [h]
    apply below <;> try rw [← e]
    all_goals omega
  · have h := periodic n b (w-3*m) 0 3
    rw [← e, mul_zero, add_zero, show w-3*m+m*3=w by ring] at h
    rw [h]
    apply below <;> try rw [← e]
    all_goals omega

def bit (n m b w : ℕ) := (1+b/m+w/m+hits n b w)%2

def answer (n m b f w : ℕ) :=
  Winding.formula (b/m) (f/m) (w/m-1) (bit n m b w)

/-- The previous 3 by 3 truth table applies to this new bit. -/
theorem table_ok {m b f w : ℕ} (n : ℕ) (scale : m = 2^n)
    (g : Good m b f w) (cap : b+f+2 ≤ 3*m) :
    answer n m b f w = if 4*m ≤ w then 1 else 0 := by
  obtain ⟨pop, br, fl, mr, ml⟩ := g
  have hm : 0 < m := by rw [scale]; positivity
  have eq : (m:ℤ) = 2^n := by exact_mod_cast scale
  have b1 := (cuts hm b).1
  have b2 := (cuts hm b).2.1
  have b3 := (cuts hm b).2.2.1
  have f1 := (cuts hm f).1
  have f2 := (cuts hm f).2.1
  have f3 := (cuts hm f).2.2.1
  obtain ⟨w1,w2,w3,w4,w5,w6,w7⟩ := cuts hm w
  have bu : b/m < 3 := by omega
  have fu : f/m < 3 := by omega
  have wu : w/m-1 < 6 := by omega
  have uu : bit n m b w < 2 := by unfold bit; omega
  have b0 := Nat.zero_le (b/m)
  have rc : w/m-1=3 → (f/m=1 → bit n m b w=1) ∧ (b/m=2 → bit n m b w=0) := by
    intro hw
    obtain ⟨marg, _⟩ := mr (by omega)
    have h := positive (b := b) (f := f) (w := w) n eq (by omega)
      (by omega) (by omega) (by omega) (by omega)
    have ew : w/m=4 := by omega
    constructor
    · intro he
      unfold bit
      rw [ew, h (by omega)]
      split
      · rw [show b/m=0 by omega]
      · rw [show b/m=1 by omega]
    · intro he
      unfold bit
      rw [ew, h (by omega), if_neg (by omega), he]
  have lc : w/m-1=2 → (b/m=1 → bit n m b w=1) ∧ (f/m=2 → bit n m b w=0) := by
    intro hw
    obtain ⟨marg, edge⟩ := ml (by omega)
    have h := negative (b := b) (f := f) (w := w) n eq (by omega)
      (by omega) (by omega) (by omega)
    have ew : w/m=3 := by omega
    constructor
    · intro he
      unfold bit
      rw [ew, h (by omega), he]
    · intro he
      unfold bit
      rw [ew, h (by omega), show b/m=0 by omega]
  have bl : b/m=0 ∨ 1 ≤ b/m := Nat.eq_zero_or_pos _
  have fl' : f/m=0 ∨ 1 ≤ f/m := Nat.eq_zero_or_pos _
  have ad : Winding.admissible (b/m) (f/m) (w/m-1) (bit n m b w) := by
    unfold Winding.admissible
    refine ⟨?_, ?_, ?_, ?_, ?_, fun e => (rc e).1, fun e => (rc e).2,
      fun e => (lc e).1, fun e => (lc e).2⟩ <;> omega
  have val := Winding.table ⟨_,bu⟩ ⟨_,fu⟩ ⟨_,wu⟩ ⟨_,uu⟩ ad
  change answer n m b f w = (if w/m-1 ≥ 3 then 1 else 0) at val
  exact val.trans (if_congr (by omega) rfl rfl)

/-- One extension for both answers at every population up to 3mh-h.
    x,y are the negative counts ordered by the answer, r the winning excess. -/
theorem common {m h x y r : ℕ} (n : ℕ) (scale : m = 2^n)
    (hp : 0 < h) (population : x+y+1+h ≤ 3*m*h)
    (side : r ≤ x) (margin : x+y ≤ 3*r+1) :
    answer n m (x/h) (y/h) ((4*m*h+r)/h) = 1 ∧
    answer n m (y/h) (x/h) ((4*m*h-1-r)/h) = 0 := by
  have hm : 0 < m := by rw [scale]; positivity
  have cap : x+y+1 ≤ (3*m-1)*h := by rw [Nat.sub_mul, one_mul]; omega
  obtain ⟨pop, win, sum, edge⟩ := RoundedTest.inclusive hp cap side margin
  have len : r < 4*m*h := by
    rw [mul_assoc]
    rw [mul_assoc 3] at population
    omega
  rw [reflection hp len, Nat.add_comm (4*m*h), Nat.add_mul_div_right _ _ hp]
  have hX := Nat.zero_le (x/h)
  have hY := Nat.zero_le (y/h)
  have hR := Nat.zero_le (r/h)
  have g : Good m (x/h) (y/h) (r/h+4*m) := by
    unfold Good
    refine ⟨?_,?_,?_,?_,?_⟩ <;> omega
  have g' : Good m (y/h) (x/h) (4*m-1-r/h) := by
    unfold Good
    refine ⟨?_,?_,?_,?_,?_⟩ <;> omega
  rw [table_ok n scale g (by omega), table_ok n scale g' (by omega),
      if_pos (by omega), if_neg (by omega)]
  exact ⟨rfl,rfl⟩

#print axioms positive
#print axioms negative
#print axioms table_ok
#print axioms common
end FirstCap
