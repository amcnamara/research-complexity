import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Abel

/- Independent checks for the full flag and the order quantifier.
The face classification and the activation of the block hypotheses
are geometric arguments in review.md. -/
namespace FlagAudit

section Chart

variable {B I P : Type*} [AddCommGroup B] [AddCommGroup I] [AddCommGroup P]

/-- After eliminating the central single, B contains the surviving base
and old pyramids, I the incident pairs and P the internal neighbor pairs.
The two kinds of new apex columns give this integral shear. -/
def columns (L : I →+ B) (H : P →+ B) (N : P →+ I) :
    B × I × P ≃+ B × I × P where
  toFun x := (x.1 + L x.2.1 + H x.2.2, x.2.1 + N x.2.2, x.2.2)
  invFun y := (y.1 - H y.2.2 - L (y.2.1 - N y.2.2), y.2.1 - N y.2.2, y.2.2)
  left_inv x := by simp
  right_inv x := by simp
  map_add' x y := by
    simp only [Prod.fst_add, Prod.snd_add, map_add, Prod.mk_add_mk]
    exact Prod.ext (by dsimp; abel) (Prod.ext (by dsimp; abel) rfl)

/-- The deleted coordinate is an integral function of the others.
An ambient difference divisible by two was already divisible in the
abstract chart. No mod-two test is lost on a change of coordinates. -/
theorem chart_saturated {V : Type*} [AddCommGroup V] (e : V ≃+ V)
    (f : V →+ ℤ) (x : V) :
    (∃ y : ℤ × V, (f (e x), e x) = y + y) ↔ ∃ z, x = z + z := by
  constructor
  · rintro ⟨y, h⟩
    refine ⟨e.symm y.2, ?_⟩
    have h' : e x = y.2 + y.2 := congrArg Prod.snd h
    simpa using congrArg e.symm h'
  · rintro ⟨z, rfl⟩
    exact ⟨(f (e z), e z), by simp⟩

end Chart

/-- U i is the reduced saturated tangent of the next smaller face.
Apply with the binary field, ordering indices by increasing dimension. -/
theorem independent {ι K V : Type*} [Fintype ι] [LinearOrder ι]
    [Field K] [AddCommGroup V] [Module K V] (d : ι → V) (U : ι → Submodule K V)
    (nested : ∀ i j, i < j → d i ∈ U j) (outside : ∀ i, d i ∉ U i) :
    LinearIndependent K d := by
  classical
  refine Fintype.linearIndependent_iff.mpr ?_
  intro c relation i
  by_contra h
  let S := Finset.univ.filter fun j => c j ≠ 0
  have hs : S.Nonempty := ⟨i, Finset.mem_filter.mpr ⟨Finset.mem_univ i, h⟩⟩
  let k := S.max' hs
  have hk : c k ≠ 0 := (Finset.mem_filter.mp (S.max'_mem hs)).2
  have rest : (∑ j ∈ Finset.univ.erase k, c j • d j) ∈ U k := by
    refine (U k).sum_mem ?_
    intro j hj
    by_cases z : c j = 0
    · simp [z]
    · have hjS : j ∈ S := Finset.mem_filter.mpr ⟨Finset.mem_univ j, z⟩
      have hjk : j < k := lt_of_le_of_ne (S.le_max' j hjS) (Finset.mem_erase.mp hj).1
      exact (U k).smul_mem _ (nested j k hjk)
  rw [← Finset.sum_erase_add _ _ (Finset.mem_univ k)] at relation
  apply outside k
  apply ((U k).smul_mem_iff hk).mp
  rw [eq_neg_of_add_eq_zero_right relation]
  exact (U k).neg_mem rest

section Exposure
variable {V R : Type*} [AddCommGroup V] [AddCommGroup R]

/-- Strict winners of integral functionals on a finite candidate set. -/
def Wins (A : Set V) (u : V →+ ℤ) (x : V) :=
  x ∈ A ∧ ∀ y ∈ A, y ≠ x → u y < u x

def colors (r : V →+ R) (A : Set V) : Set R :=
  {c | ∃ x u, Wins A u x ∧ r x = c}

/-- One cannot drop a residue by putting the same even summand on a wire.
A small perturbation resolves the other summand, including identical sums. -/
theorem even_padding (A B : Finset V) (nb : B.Nonempty) (r : V →+ R)
    (invisible : ∀ y ∈ B, r y = 0)
    (t : V →+ ℤ) (separate : Set.InjOn t (B : Set V))
    (M : ℤ) (pos : 0 < M)
    (small : ∀ x y, (x ∈ A ∨ x ∈ B) → (y ∈ A ∨ y ∈ B) → t x < M + t y) :
    colors r (Set.image2 (· + ·) (A : Set V) (B : Set V)) = colors r A := by
  ext c
  constructor
  · rintro ⟨z,u,⟨⟨x,hx,y,hy,rfl⟩,win⟩,rfl⟩
    refine ⟨x,u,⟨hx,?_⟩,by rw [map_add, invisible y hy, add_zero]⟩
    intro a ha ne
    have lt := win (a+y) ⟨a,ha,y,hy,rfl⟩ (fun eq => ne (add_right_cancel eq))
    simpa only [map_add, add_lt_add_iff_right] using lt
  · rintro ⟨x,u,⟨hx,win⟩,rfl⟩
    let v := M • u + t
    have formula (a) : v a = M * u a + t a := by simp [v]
    have keep (a b) (ha : a ∈ A ∨ a ∈ B) (hb : b ∈ A ∨ b ∈ B)
        (lt : u a < u b) : v a < v b := by
      rw [formula, formula]
      have mult := Int.mul_le_mul_of_nonneg_left (show u a + 1 ≤ u b by omega) pos.le
      rw [mul_add, mul_one] at mult
      have gap := small a b ha hb
      omega
    obtain ⟨y,hy,top⟩ := B.exists_max_image v nb
    have wy : Wins B v y := by
      refine ⟨hy, ?_⟩
      intro b hb ne
      have le := top b hb
      rcases lt_trichotomy (u b) (u y) with lt | eq | gt
      · exact keep b y (.inr hb) (.inr hy) lt
      · have diff : t b ≠ t y := fun h => ne (separate hb hy h)
        rw [formula, formula, eq] at le ⊢
        omega
      · exact (not_lt_of_ge le (keep y b (.inr hy) (.inr hb) gt)).elim
    refine ⟨x+y,v,⟨⟨x,hx,y,hy,rfl⟩,?_⟩,by rw [map_add, invisible y hy, add_zero]⟩
    rintro _ ⟨a,ha,b,hb,rfl⟩ ne
    rw [map_add, map_add]
    by_cases eq : a = x
    · subst a
      exact add_lt_add_left (wy.2 b hb (fun e => ne (by rw [e]))) _
    · exact add_lt_add_of_lt_of_le (keep a x (.inl ha) (.inl hx) (win a ha eq)) (top b hb)

end Exposure

/-- Index only physical maxima. Every maximum in a lower block is
downstream of the preceding distinguished gate. No assumption is
made about the mixed states of lower blocks at the current center. -/
theorem order_forced {G : Type*} (D k : ℕ) (level pos : G → ℕ)
    (h : ℕ → G) (mix : G → Prop) (hd : k ≤ D)
    (place : ∀ j, 1 ≤ j → j ≤ D → level (h j) = j)
    (dep : ∀ g, level g < D → pos (h (level g + 1)) < pos g)
    (hit : mix (h k)) (above : ∀ g, k < level g → ¬ mix g)
    (same : ∀ g, level g = k → mix g → g = h k) :
    mix (h k) ∧ ∀ g, mix g → g = h k ∨ pos (h k) < pos g := by
  have before (g : G) (lo : level g < k) : pos (h k) < pos g := by
    suffices aux : ∀ n : ℕ, ∀ x : G, k - level x = n → level x < k → pos (h k) < pos x from
      aux _ g rfl lo
    intro n
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro x eq lt
      have step := dep x (lt_of_lt_of_le lt hd)
      by_cases last : level x + 1 = k
      · rwa [last] at step
      · have ax := place (level x + 1) (by omega) (by omega)
        exact lt_trans (ih (k - (level x + 1)) (by omega) _ (by rw [ax]) (by omega)) step
  refine ⟨hit, ?_⟩
  intro g mixed
  rcases lt_trichotomy (level g) k with low | exactLevel | high
  · exact Or.inr (before g low)
  · exact Or.inl (same g exactLevel mixed)
  · exact (above g high mixed).elim

#print axioms columns
#print axioms chart_saturated
#print axioms independent
#print axioms even_padding
#print axioms order_forced
end FlagAudit
