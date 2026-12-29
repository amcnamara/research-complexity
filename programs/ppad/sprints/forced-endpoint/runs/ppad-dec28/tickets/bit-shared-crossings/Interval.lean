import Std

/- Integer intervals within one class of descriptions. The tree records
   conditional multiplicities for successive bits of the extension. -/
namespace Interval

def code (N B l : Nat) := (l*B+(N-1))/N

theorem address (N B l w : Nat) (n : 0 < N) (b : 0 < B)
    (fit : l+w ≤ N) (heavy : N < w*B) :
    code N B l < B ∧ l ≤ code N B l*N/B ∧ code N B l*N/B < l+w := by
  let q := code N B l
  have upper : q*N ≤ l*B+(N-1) := Nat.div_mul_le_self _ _
  have lo : l*B ≤ q*N := by
    have h := Nat.div_add_mod (l*B+(N-1)) N
    have p := Nat.mod_lt (l*B+(N-1)) n
    rw [Nat.mul_comm N] at h
    unfold q code
    omega
  have hi : q*N < (l+w)*B := by rw [Nat.add_mul]; omega
  have lim : q*N < B*N := by
    exact Nat.lt_of_lt_of_le hi (by rw [Nat.mul_comm B]; exact Nat.mul_le_mul_right B fit)
  exact ⟨(Nat.mul_lt_mul_right n).mp lim,
    (Nat.le_div_iff_mul_le b).mpr lo, (Nat.div_lt_iff_lt_mul b).mpr hi⟩

inductive Tree where
  | leaf (weight : Nat)
  | split (left right : Tree)

def mass : Tree → Nat
  | .leaf w => w
  | .split l r => mass l + mass r

def locate : Tree → Nat → List Bool
  | .leaf _, _ => []
  | .split l r, i =>
      if i < mass l then false :: locate l i else true :: locate r (i-mass l)

inductive Block : Tree → List Bool → Nat → Nat → Prop
  | leaf (w : Nat) : Block (.leaf w) [] 0 w
  | left {l t a w} (r) (h : Block l t a w) :
    Block (.split l r) (false :: t) a w
  | right {r t a w} (l) (h : Block r t a w) :
    Block (.split l r) (true :: t) (mass l+a) w

theorem block_spec {tree t a w} (h : Block tree t a w) :
    a+w ≤ mass tree ∧ ∀ i, a ≤ i → i < a+w → locate tree i = t := by
  induction h with
  | leaf w => simp [mass,locate]
  | @left l t a w r _ ih =>
    rw [mass]
    refine ⟨by omega, fun i lo hi => ?_⟩
    rw [locate,if_pos (show i < mass l by omega),ih.2 _ lo hi]
  | @right r t a w l _ ih =>
    rw [mass]
    refine ⟨by omega, fun i lo hi => ?_⟩
    rw [locate,if_neg (show ¬i < mass l by omega),ih.2 _ (by omega) (by omega)]

theorem decode {tree t a w B} (h : Block tree t a w) (b : 0 < B)
    (heavy : mass tree < w*B) :
    code (mass tree) B a < B ∧
    locate tree (code (mass tree) B a * mass tree / B) = t := by
  obtain ⟨fit,span⟩ := block_spec h
  have n : 0 < mass tree := by
    by_cases he : 0 < mass tree
    · exact he
    have z : w = 0 := by omega
    simp [z] at heavy
  obtain ⟨lim,lo,hi⟩ := address _ _ _ _ n b fit heavy
  exact ⟨lim,span _ lo hi⟩

/-- Two drops after the first cannot occur if the whole remaining
    prefix loss is strictly less than two thresholds. -/
theorem no_third {N a b last B : Nat} (cap : N < B*(B*last))
    (first : B*a ≤ N) (next : B*b ≤ a) (survive : last ≤ b) : False := by
  have t := Nat.mul_le_mul_left B survive
  exact (Nat.not_lt.mpr (Nat.le_trans (Nat.mul_le_mul_left B (Nat.le_trans t next)) first)) cap

#print axioms address
#print axioms block_spec
#print axioms decode
#print axioms no_third
end Interval
