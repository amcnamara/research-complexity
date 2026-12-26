import Std

/- A check of both finite carry constructions. The function on natural numbers
   denotes a row of wires. Each use in the induction is proved in range.
   W is the supplied address. H can be any eventual altered input word. -/
namespace SpliceCarry

abbrev Row := Nat → Prop

-- For i > 0 and t = 0,1 these read the unary slots 2*i-t and 2*i-t-1.
-- Out-of-range slots are zero and slot zero is one.
def half (c W t i : Nat) : Prop :=
  2*i ≤ c+t ∨ (W%2 = 1 ∧ 2*i ≤ c+t+1)

theorem halfSpec (c W t i : Nat) : half c W t i ↔ i ≤ (c + W%2 + t)/2 := by
  unfold half
  omega

def demand (D : Row) (W p k : Nat) : Prop :=
  D (k/2) ∨ ((if k%2 = 0 then W%2 = 1 ∧ p = 1 else W%2 = 1 ∨ p = 1) ∧ D (k/2+1))

theorem demandSpec {D : Row} {A N W V p k : Nat}
    (contract : ∀ i, i ≤ (N+1)/2+1 → (D i ↔ A ≤ W/2 + V + i))
    (hp : p ≤ 1) (hk : k ≤ N+1) :
    demand D W p k ↔ 2*A ≤ W + 2*V + p + k := by
  unfold demand
  rw [contract _ (by omega), contract _ (by omega)]
  split <;> omega

-- The pinned method substitutes 1 in the high row and scans unary indices.
-- The replay pushes the extra unit into a second low quotient instead.
def trial (second : Bool) (D : Row) (N c W : Nat) : Prop :=
  if second then ∃ i, i ≤ (N+1)/2+1 ∧ half c W 1 i ∧ D i
  else ∃ i, i ≤ N ∧ i ≤ c ∧ demand D W 1 i

theorem trialSpec {D : Row} {A N W V c : Nat} (second : Bool)
    (contract : ∀ i, i ≤ (N+1)/2+1 → (D i ↔ A ≤ W/2 + V + i)) (hc : c ≤ N) :
    trial second D N c W ↔ 2*A ≤ c + W + 2*V + 1 := by
  unfold trial
  split
  · constructor
    · rintro ⟨i, hi, low, high⟩
      rw [halfSpec] at low
      rw [contract _ hi] at high
      omega
    · intro h
      refine ⟨(c + W%2 + 1)/2, by omega, (halfSpec ..).mpr (Nat.le_refl _), ?_⟩
      rw [contract _ (by omega)]
      omega
  · constructor
    · rintro ⟨i, hi, low, high⟩
      rw [demandSpec contract (by decide) (by omega)] at high
      omega
    · intro h
      exact ⟨c, hc, Nat.le_refl _, (demandSpec contract (by decide) (by omega)).mpr (by omega)⟩

structure Output where
  thresholds : Row
  replaceAt : Row

def build (second : Bool) : Nat → Nat → Nat → Nat → Nat → Output
  | 0, _, _, _, _ => ⟨fun i => 1 ≤ i, fun _ => False⟩
  | b+1, N, c, W, H =>
    let up := build second b ((N+1)/2) ((c+W%2)/2) (W/2) (H/2)
    ⟨demand up.thresholds W (H%2), fun
      | 0 => trial second up.thresholds N c W
      | j+1 => up.replaceAt j⟩

-- H with all digits up to and including j dropped, keeping their places.
def above (H j : Nat) := H / 2^(j+1) * 2^(j+1)

theorem above_succ (H j : Nat) : above H (j+1) = above (H/2) j * 2 := by
  unfold above
  rw [Nat.div_div_eq_div_mul, Nat.pow_succ 2 (j+1), Nat.mul_comm 2 (2^(j+1)),
      Nat.mul_assoc]

theorem allRows (second : Bool) (b N c W H : Nat)
    (hc : c ≤ N) (hw : W < 2^b) (hh : H < 2^b) :
    (∀ i, i ≤ N+1 → ((build second b N c W H).thresholds i ↔ 2^b ≤ W + H + i)) ∧
    (∀ j, j < b → ((build second b N c W H).replaceAt j ↔
      2^b ≤ c + W + above H j + 2^j)) := by
  induction b generalizing N c W H with
  | zero =>
    simp only [Nat.pow_zero] at hw hh
    simp only [build, Nat.pow_zero]
    constructor <;> intros <;> omega
  | succ b ih =>
    rw [Nat.pow_succ] at hw hh ⊢
    obtain ⟨D, Z⟩ := ih ((N+1)/2) ((c+W%2)/2) (W/2) (H/2)
      (by omega) (by omega) (by omega)
    constructor
    · intro i hi
      rw [build]
      simp only
      rw [demandSpec D (by omega) hi]
      omega
    · rintro (_ | j) hj
      · rw [build]
        simp only [above, Nat.pow_one, Nat.pow_zero]
        rw [trialSpec second D hc]
        omega
      · rw [build]
        simp only
        rw [Z j (by omega), above_succ, Nat.pow_succ 2 j]
        omega

#print axioms halfSpec
#print axioms demandSpec
#print axioms trialSpec
#print axioms allRows
end SpliceCarry
