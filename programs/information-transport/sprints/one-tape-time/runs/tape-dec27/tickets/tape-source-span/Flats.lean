import Grid

/-! Rank-independent transfer to any finite conjunction of signed parity tests. -/

noncomputable section
namespace SpanSource
open Finset MvPolynomial
open scoped Classical

variable {F I : Type} [Field F] [Fintype I] {d : ℕ}

def parity (s : Sign F) (w x : I → F) := s.val (dot w x)

lemma parity_add (s : Sign F) (w z x : I → F) :
    parity s (w + z) x = parity s w x * parity s z x := by
  simp only [parity,dot,Pi.add_apply,add_mul,sum_add_distrib,s.shift]

def target (b : Bool) : ℝ := if b then -1 else 1

/-- In characteristic two each next parity factor is 0 or 1. -/
def cut (s : Sign F) : List ((I → F) × Bool) → (I → F) → ℝ
  | [], _ => 1
  | (z,b) :: L, x => (1 + target b * parity s z x) / 2 * cut s L x

lemma target_abs (b : Bool) : |target b| = 1 := by
  cases b <;> simp [target]

theorem cut_indicator (s : Sign F) (two : (2 : F) = 0)
    (L : List ((I → F) × Bool)) (x : I → F) :
    cut s L x = if ∀ z ∈ L, parity s z.1 x = target z.2 then 1 else 0 := by
  induction L with
  | nil => simp [cut]
  | cons z L ih =>
    rcases z with ⟨z,b⟩
    have sq : parity s z x * parity s z x = 1 := by
      unfold parity
      rw [← s.shift, ← two_mul, two, zero_mul, s.unit]
    have disj : parity s z x = -1 ∨ parity s z x = 1 := by
      have h : (parity s z x + 1) * (parity s z x - 1) = 0 := by linarith
      rcases mul_eq_zero.mp h with h | h
      · left; linarith
      · right; linarith
    rw [cut,ih]
    simp only [List.forall_mem_cons]
    cases b <;> rcases disj with h|h <;> norm_num [target,h]

def combine {X : Type} (b : Bool) (f g : X → ℝ) (x : X) := (f x + target b * g x)/2

theorem mean_combine {X : Type} (S : Finset X) (b : Bool) (f g : X → ℝ) :
    mean S (combine b f g) = (mean S f + target b * mean S g)/2 := by
  simp only [mean,combine,← sum_div,sum_add_distrib,← mul_sum]
  ring

variable [Fintype F]

omit [Fintype I] in
theorem sample_combine (G : Finset (Fin d → F)) (P : I → MvPolynomial (Fin d) F)
    (b : Bool) (f g : (I → F) → ℝ) :
    sample G P (combine b f g) = (sample G P f + target b * sample G P g)/2 := by
  unfold sample
  let l (h : (I → F) → ℝ) (v : Fin d → F) (a : F) := h (point P v a)
  change mean G (fun v => mean univ (combine b (l f v) (l g v))) = _
  simp_rw [mean_combine]
  exact mean_combine G b (fun v => mean univ (l f v)) (fun v => mean univ (l g v))

def twist (s : Sign F) (L : List ((I → F) × Bool)) (w x : I → F) :=
  parity s w x * cut s L x

omit [Fintype F] in
theorem twist_step (s : Sign F) (L : List ((I → F) × Bool)) (w z : I → F) (b : Bool) :
    twist s ((z,b) :: L) w = combine b (twist s L w) (twist s L (w + z)) := by
  funext x
  simp only [twist,cut,combine,parity_add]
  ring

lemma combine_bound {a b u v δ : ℝ} (bit : Bool)
    (ha : |a - u| ≤ δ) (hb : |b - v| ≤ δ) :
    |(a+target bit*b)/2 - (u+target bit*v)/2| ≤ δ := by
  rw [show (a+target bit*b)/2 - (u+target bit*v)/2 =
    ((a-u) + target bit * (b-v))/2 by ring,abs_div,abs_of_pos (by norm_num : (0:ℝ)<2)]
  have h := abs_add_le (a-u) (target bit * (b-v))
  rw [abs_mul,target_abs,one_mul] at h
  linarith

theorem flatBound (s : Sign F) {U : Finset F} {G : Finset (Fin d → F)}
    (hu : U.Nonempty) (hg : G.Nonempty) (sub : G ⊆ Fintype.piFinset fun _ => U)
    (dense : U.card ^ d ≤ 4 * G.card) {P : I → MvPolynomial (Fin d) F} {e : ℕ}
    (bound : ∀ i, (P i).totalDegree ≤ e) (indep : ∀ w, w ≠ 0 → form P w ≠ 0)
    (L : List ((I → F) × Bool)) :
    |sample G P (cut s L) - mean univ (cut s L)| ≤ 4 * (e:ℝ) / U.card := by
  have core (l : List ((I → F) × Bool)) (w : I → F) :
      |sample G P (twist s l w) - mean univ (twist s l w)| ≤ 4 * (e:ℝ) / U.card := by
    induction l generalizing w with
    | nil =>
      have he : twist s [] w = fun x => s.val (dot w x) := by
        funext x
        simp [twist,cut,parity]
      rw [he]
      exact parityBound s hu hg sub dense bound indep w
    | cons z l ih =>
      rcases z with ⟨z,b⟩
      rw [twist_step, sample_combine, mean_combine]
      exact combine_bound b (ih w) (ih (w+z))
  have he : twist s L 0 = cut s L := by
    funext x
    simp [twist,parity,dot,s.unit]
  exact he ▸ core L 0

end SpanSource

#print axioms SpanSource.cut_indicator
#print axioms SpanSource.flatBound
