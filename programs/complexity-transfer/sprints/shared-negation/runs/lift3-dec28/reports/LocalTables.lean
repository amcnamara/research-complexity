import Mathlib.Tactic

/- Tags record a linear combination of the probes and a right side.
   A small support may be absorbed into the exceptional set. -/
namespace LiftThree.LocalTables

variable {I A : Type*} [AddCommGroup A]

def Closed (S : Finset A) : Prop :=
  0 ∈ S ∧ ∀ x ∈ S, ∀ y ∈ S, x + y ∈ S

theorem double [DecidableEq A] (binary : ∀ a : A, a + a = 0)
    (S : Finset A) (hs : Closed S) (u : A) (hu : u ∉ S) :
    let T := S ∪ S.image (· + u)
    Closed T ∧ T.card = 2 * S.card := by
  dsimp
  have hd : Disjoint S (S.image (· + u)) := by
    rw [Finset.disjoint_left]
    intro a ha hb
    obtain ⟨b, h, rfl⟩ := Finset.mem_image.mp hb
    have k := hs.2 b h _ ha
    rw [← add_assoc, binary, zero_add] at k
    exact hu k
  refine ⟨⟨Finset.mem_union_left _ hs.1, ?_⟩, ?_⟩
  · intro x hx y hy
    rcases Finset.mem_union.mp hx with hx|hx <;>
      rcases Finset.mem_union.mp hy with hy|hy
    · exact Finset.mem_union_left _ (hs.2 _ hx _ hy)
    · obtain ⟨b, h, rfl⟩ := Finset.mem_image.mp hy
      rw [← add_assoc]
      exact Finset.mem_union_right _ (Finset.mem_image_of_mem _ (hs.2 _ hx _ h))
    · obtain ⟨a, h, rfl⟩ := Finset.mem_image.mp hx
      rw [add_right_comm]
      exact Finset.mem_union_right _ (Finset.mem_image_of_mem _ (hs.2 _ h _ hy))
    · obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp hx
      obtain ⟨b, hb, rfl⟩ := Finset.mem_image.mp hy
      rw [add_add_add_comm, binary, add_zero]
      exact Finset.mem_union_left _ (hs.2 _ ha _ hb)
  · rw [Finset.card_union_of_disjoint hd,
      Finset.card_image_of_injective _ (add_left_injective u), two_mul]

/-- W c x F says that tag x is witnessed by at most c equations
    with residual support inside F. Ruling out a bad tag bounds the growth. -/
theorem absorb [DecidableEq I]
    (W : ℕ → A → Finset I → Prop) (p b q : ℕ)
    (binary : ∀ a : A, a + a = 0)
    (start : W 0 0 ∅)
    (mono : ∀ c d x F G, c ≤ d → F ⊆ G → W c x F → W d x G)
    (combine : ∀ c d x y F G, W c x F → W d y G → W (c+d) (x+y) (F ∪ G))
    (bound : ∀ (S : Finset A) (F : Finset I), Closed S → F.card ≤ (p+1)*q →
      (∀ x ∈ S, W ((p+1)*b) x F) → S.card ≤ 2^p) :
    ∃ (S : Finset A) (F : Finset I), Closed S ∧ F.card ≤ p*q ∧
      (∀ x ∈ S, W (p*b) x F) ∧
      ∀ x E, Finset.card E ≤ q → W b x (F ∪ E) → x ∈ S := by
  classical
  by_contra! fail
  have build : ∀ n ≤ p+1, ∃ (S : Finset A) (F : Finset I),
      Closed S ∧ F.card ≤ n*q ∧ (∀ x ∈ S, W (n*b) x F) ∧ S.card = 2^n := by
    intro n
    induction n with
    | zero =>
      intro _
      refine ⟨{0}, ∅, ?_, by simp, ?_, by simp⟩
      · simp [Closed]
      · simpa using start
    | succ n ih =>
      intro hn
      have hp : n ≤ p := by omega
      obtain ⟨S,F,hS,hF,hW,hc⟩ := ih (by omega)
      obtain ⟨x,E,hE,hx,hout⟩ := fail S F hS (hF.trans (Nat.mul_le_mul_right q hp))
        (fun y hy => mono _ _ _ _ _ (Nat.mul_le_mul_right b hp) (by rfl) (hW y hy))
      obtain ⟨hT,ht⟩ := double binary S hS x hout
      refine ⟨S ∪ S.image (· + x), F ∪ E, hT, ?_, ?_, ?_⟩
      · rw [Nat.succ_mul]
        exact (Finset.card_union_le _ _).trans (Nat.add_le_add hF hE)
      · intro y hy
        rw [Nat.succ_mul]
        rcases Finset.mem_union.mp hy with h|h
        · exact mono _ _ _ _ _ (Nat.le_add_right _ _) Finset.subset_union_left (hW _ h)
        · obtain ⟨a, ha, rfl⟩ := Finset.mem_image.mp h
          simpa [Finset.union_assoc] using combine _ _ _ _ _ _ (hW _ ha) hx
      · rw [ht,hc,pow_succ,mul_comm]
  obtain ⟨S,F,hS,hF,hW,hc⟩ := build (p+1) le_rfl
  have h := bound S F hS hF hW
  rw [hc, pow_succ] at h
  have : 0 < 2^p := by positivity
  omega

/-- Dual tests for the existence of a completion with fixed output and
    prescribed values on a small table. Both sets of requirements go in y. -/
theorem complete {K V Y : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup Y] [Module K Y] (L : V →ₗ[K] Y) (y : Y)
    (consistent : ∀ f : Module.Dual K Y, (∀ x, f (L x) = 0) → f y = 0) :
    ∃ x, L x = y := by
  change y ∈ LinearMap.range L
  by_contra hy
  obtain ⟨f,hf,zero⟩ := Submodule.exists_dual_map_eq_bot_of_nmem hy inferInstance
  apply hf
  apply consistent
  intro x
  have mem : f (L x) ∈ (LinearMap.range L).map f :=
    ⟨L x, ⟨x, rfl⟩, rfl⟩
  rwa [zero, Submodule.mem_bot] at mem

#print axioms double
#print axioms absorb
#print axioms complete

end LiftThree.LocalTables
