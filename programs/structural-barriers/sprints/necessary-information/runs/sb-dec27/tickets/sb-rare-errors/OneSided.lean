import Early
import Mathlib.Tactic.Linarith

/-! Total size under perfect soundness. The seed is sound on all
inputs. Its diagonal acceptance probability averaged over indices and
tables is at least one third. The gate model supplies the path interface. -/

namespace SoundScan
open PartialRead FullRead Finset
open scoped Classical
noncomputable section

variable {n s L m k : ℕ} {V : Type} [Fintype V] (P : Paths n L s (Addr n) V)

def yes (x : Table n) := univ.filter fun i => P.answer x i = true

theorem linear (G : Sound P)
    (label : V → Option (Addr n)) (target : ∀ x i, P.live x i → ∃ v, label v = some i)
    (avg : 2^n * Fintype.card (Table n) ≤ 3 * ∑ x, (yes P x).card) :
    2^n ≤ 3*Fintype.card V := by
  have bound (x) : (yes P x).card ≤ Fintype.card V := by
    have sub : (yes P x).image some ⊆ univ.image label := by
      intro v hv
      obtain ⟨i,hi,rfl⟩ := mem_image.mp hv
      obtain ⟨w,hw⟩ := target x i (G.live x i (mem_filter.mp hi).2)
      exact mem_image.mpr ⟨w,mem_univ _,hw⟩
    have h := (card_le_card sub).trans card_image_le
    rwa [card_image_of_injective _ (Option.some_injective _),card_univ] at h
  have all := sum_le_sum (s := univ) fun x _ => bound x
  rw [sum_const,card_univ,nsmul_eq_mul,Nat.cast_id] at all
  apply Nat.le_of_mul_le_mul_right _ (Fintype.card_pos (α := Table n))
  exact (avg.trans (Nat.mul_le_mul_left 3 all)).trans (by rw [Nat.mul_assoc,
    Nat.mul_comm (Fintype.card V)])

include P in
theorem length (small : 2*s ≤ L) : L+1 ≤ 2*Fintype.card V := by
  let i : Addr n := fun _ => false
  let x : Table n := fun _ => false
  have sub : ((range (L+1)) \ P.H x i).card ≤ (univ : Finset V).card := by
    refine card_le_card_of_injOn (P.visit x i) (fun _ _ => mem_univ _) ?_
    intro a ha b hb eq
    obtain ⟨ua,va⟩ := mem_sdiff.mp ha
    obtain ⟨ub,vb⟩ := mem_sdiff.mp hb
    have e := congrArg P.rank eq
    rwa [P.ranked x i a (Nat.le_of_lt_succ (mem_range.mp ua)) va,
      P.ranked x i b (Nat.le_of_lt_succ (mem_range.mp ub)) vb] at e
  rw [card_univ] at sub
  have e := (le_card_sdiff (P.H x i) (range (L+1))).trans sub
  rw [card_range] at e
  have := P.holes x i
  omega

private lemma growth (n : ℕ) (hn : 32 ≤ n) : n^2 ≤ 2^(n/2) := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    by_cases h : n ≤ 33
    · rcases (show n = 32 ∨ n = 33 by omega) with rfl|rfl <;> decide
    have hp := ih (n-2) (by omega) (by omega)
    rw [show n/2 = (n-2)/2+1 by omega,pow_succ]
    have : (n-2+2)^2 ≤ (n-2)^2*2 := by
      have : 32 ≤ n-2 := by omega
      nlinarith
    rw [Nat.sub_add_cancel (by omega : 2 ≤ n)] at this
    exact this.trans (Nat.mul_le_mul_right _ hp)

theorem spacing (hm : 32 ≤ m) (le : m ≤ n) (hk : k = m/2) (hs : s < 2*2^(n-m)) :
    32*s ≤ 2^(n-k) ∧ n*m ≤ 2^(n-k) ∧ 2^(n-m)+6*n ≤ 2^(n-k) := by
  have gap : 64*2^(n-m) ≤ 2^(n-k) := by
    rw [show 64 = 2^6 by decide,← pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have sq : n^2 ≤ 2^(n-k) :=
    (growth n (by omega)).trans (Nat.pow_le_pow_right (by decide) (by omega))
  have lin : 32*n ≤ n^2 := by rw [pow_two]; exact Nat.mul_le_mul_right _ (by omega)
  refine ⟨by omega,?_,by omega⟩
  exact (Nat.mul_le_mul_left n le).trans (by rwa [← pow_two])

theorem sparse {N : ℕ} (hn : 32 ≤ n) (cheap : N < n*2^n) :
    16*(N+N*N) < 2^(6*n) := by
  have l : N ≤ 2^(2*n) := cheap.le.trans (by
    rw [two_mul,pow_add]; exact Nat.mul_le_mul_right _ Nat.lt_two_pow_self.le)
  have r : N*N ≤ 2^(4*n) :=
    (Nat.mul_le_mul l l).trans (by rw [← pow_add,show 2*n+2*n = 4*n by omega])
  have u := l.trans (Nat.pow_le_pow_right (by decide) (show 2*n ≤ 4*n by omega))
  apply lt_of_le_of_lt (by omega : 16*(N+N*N) ≤ 32*2^(4*n))
  rw [show 32 = 2^5 by decide,← pow_add]
  exact Nat.pow_lt_pow_right (by decide) (by omega)

theorem combine {h N F E J : ℕ} (many : h ≤ 4*(E+J))
    (early : m*E ≤ 560*N) (late : (F-s)*J ≤ 6*n*N)
    (small : 32*s ≤ F) (room : n*m ≤ F) (pos : 0 < F) :
    m*h ≤ 2288*N := by
  have l : m*J ≤ 12*N := by
    apply Nat.le_of_mul_le_mul_left _ pos
    have enough : F ≤ 2*(F-s) := by omega
    linarith only [Nat.mul_le_mul_right (m*J) enough,
      Nat.mul_le_mul_right (2*m) late,Nat.mul_le_mul_right (12*N) room]
  linarith only [Nat.mul_le_mul_left m many,early,l]

theorem size (G : Sound P) (mn : m ≤ n) (hs : s < 2*2^(n-m)) (fill : 2^n ≤ L)
    (label : V → Option (Addr n)) (target : ∀ x i, P.live x i → ∃ v, label v = some i)
    (avg : 2^n * Fintype.card (Table n) ≤ 3 * ∑ x, (yes P x).card) :
    (1+m)*2^n ≤ 2291*Fintype.card V := by
  have base := linear P G label target avg
  suffices m*2^n ≤ 2288*Fintype.card V by rw [add_mul,one_mul]; omega
  by_cases hm : 32 ≤ m
  · by_cases cheap : Fintype.card V < n*2^n
    · have av : Fintype.card (Addr n)*Fintype.card (Table n) ≤ 3 * ∑ x, (yes P x).card := by
        simpa only [Addr,Fintype.card_fun,Fintype.card_fin,Fintype.card_bool] using avg
      obtain ⟨x,h₁,h₂,out⟩ := typical (yes P) (allGroups G m) (exits P)
        (group_count G m) (exit_count P) av (sparse (by omega) cheap)
      obtain ⟨small,room,space⟩ := spacing hm mn rfl hs
      have len := length P (by
        have := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.sub_le n (m/2))
        omega)
      have sub : yes P x ⊆ earlySet P (m/2) x ∪ lateSet P (m/2) x := by
        intro i hi
        obtain ⟨u,a⟩ := mem_filter.mp hi
        by_cases e : P.early (m/2) x i
        · exact mem_union_left _ (mem_filter.mpr ⟨u,a,e⟩)
        exact mem_union_right _ (mem_filter.mpr ⟨u,a,e⟩)
      rw [show Fintype.card (Addr n) = 2^n by simp [Addr,Fintype.card_fun]] at out
      exact combine (out.trans (Nat.mul_le_mul_left _ ((card_le_card sub).trans
        (card_union_le _ _)))) (early_count G x hm mn rfl small space h₁ len fill)
        (late_count P G (m/2) x h₂) small room (Nat.two_pow_pos _)
    have := Nat.mul_le_mul_right (2^n) mn
    omega
  have := Nat.mul_le_mul_right (2^n) (show m ≤ 32 by omega)
  omega

#print axioms size
end
end SoundScan
