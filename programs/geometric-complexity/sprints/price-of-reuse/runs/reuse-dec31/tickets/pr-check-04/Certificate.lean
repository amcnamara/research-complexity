import Averaging
import Caps

/-! Link the Euclidean separation at a fixed end to edge selection.
The generators for the common correction count once per source, and
the other generators need not be incident edges. -/
open Finset
namespace DirectionCheck

variable {P R V : Type*} [DecidableEq R] [NormedAddCommGroup V]
    [InnerProductSpace ℝ V] [DecidableEq V]

/-- N is the actual neighborhood. A is the advance list, U is the
common list and G the individual incidence lists. The error e is the
actual feasible remainder in the cube. -/
structure Witness (N : Finset R) (A : Finset V) (k s : ℕ) (d : ℝ)
    (x : V) (b : R → V) where
  U : Finset V
  G : R → Finset V
  b₀ : V
  e : V
  common : U ⊆ A
  size : U.card ≤ k / 4
  localList : ∀ l ∈ N, G l ⊆ A ∧ (G l).card ≤ s
  free : b₀ ∈ Submodule.span ℝ (U : Set V)
  incidence : ∀ l ∈ N, b l ∈ Submodule.span ℝ (↑(U ∪ G l) : Set V)
  sum_eq : x = e + b₀ + ∑ l ∈ N, b l
  far : ∀ Z ⊆ A, Z.card ≤ k → ∀ y ∈ Submodule.span ℝ (Z : Set V),
    d / 65536 ≤ ‖x - (e + y)‖^2

variable {N : Finset R} {A : Finset V} {k s L : ℕ} {d : ℝ}
    {x : V} {b : R → V}

theorem survive (h : Witness N A k s d x b) (hl : 0 < L) (quota : L = k / (4*s))
    (T : Finset R) (ht : T ⊆ N) (small : T.card < L) :
    (L : ℝ)*d / 65536 ≤ (∑ l ∈ N \ T, ‖b l‖)^2 := by
  rw [mul_div_assoc]
  refine LengthCheck.length_bound _ _ hl _ ?_
  intro F hf fk y hy
  let W := T ∪ F
  have inside : W ⊆ N := union_subset ht (hf.trans sdiff_subset)
  have size : W.card ≤ 2*L := (card_union_le T F).trans (by omega)
  let Z := h.U ∪ W.biUnion h.G
  have sub : Z ⊆ A := by
    refine union_subset h.common ?_
    intro v hv
    obtain ⟨l, hw, hp⟩ := mem_biUnion.mp hv
    exact (h.localList l (inside hw)).1 hp
  have num : Z.card ≤ k := by
    have lim : 4*(L*s) ≤ k := by
      rw [quota, ← mul_assoc, mul_comm 4, mul_assoc]
      exact Nat.div_mul_le_self k (4*s)
    have hU := h.size
    have hW : (W.biUnion h.G).card ≤ 2*(L*s) := by
      calc
        _ ≤ ∑ l ∈ W, (h.G l).card := card_biUnion_le
        _ ≤ ∑ _l ∈ W, s := sum_le_sum fun l hw => (h.localList l (inside hw)).2
        _ = W.card * s := by simp
        _ ≤ 2*L*s := Nat.mul_le_mul_right _ size
        _ = _ := mul_assoc _ _ _
    exact (card_union_le h.U (W.biUnion h.G)).trans (by omega)
  let Q := Submodule.span ℝ (Z : Set V)
  have zero : h.b₀ ∈ Q := Submodule.span_mono
    (coe_subset.mpr (show h.U ⊆ Z from subset_union_left)) h.free
  have each (l) (hw : l ∈ W) : b l ∈ Q := by
    have inc : h.U ∪ h.G l ⊆ Z := union_subset_union (Subset.refl _)
      (subset_biUnion_of_mem _ hw)
    exact Submodule.span_mono (coe_subset.mpr inc) (h.incidence l (inside hw))
  have inn : y ∈ Q := by
    suffices sp : Submodule.span ℝ (b '' (F : Set R)) ≤ Q from sp hy
    apply Submodule.span_le.mpr
    rintro _ ⟨l, hl', rfl⟩
    exact each l (mem_union_right _ hl')
  have part : ∑ l ∈ T, b l ∈ Q := Q.sum_mem fun l ht' => each l (mem_union_left _ ht')
  have result := h.far Z sub num _ (Q.add_mem (Q.add_mem zero part) inn)
  have eq : x - (h.e + (h.b₀ + ∑ l ∈ T, b l + y)) = (∑ l ∈ N \ T, b l) - y := by
    have eq₁ := congrArg (fun a => a - (h.e + (h.b₀ + ∑ l ∈ T, b l + y))) h.sum_eq
    refine eq₁.trans ?_
    rw [← sum_sdiff ht]
    abel_nf
  rw [eq] at result
  exact result

variable [Fintype P] [Fintype R]

/-- Apply to any feasible decomposition on the actual graph, including a
minimizer chosen after seeing that graph. Each source has its own list. -/
theorem certificate (E : P → Finset R) (lists : P → Finset V)
    (target : P → V) (charged : P → R → V) (k s L B : ℕ)
    (hs : 0 < s) (hk : 4*s ≤ k) (quota : L = k / (4*s)) (hd : 0 < d)
    (witness : ∀ p, Witness (E p) (lists p) k s d (target p) (charged p))
    (cap : 131072 * ∑ l, (∑ p, if l ∈ E p then ‖charged p l‖ else 0)^2 ≤
      B * (Fintype.card P : ℝ) * d) :
    ∃ M, QuotaCheck.Fits E M L B ∧ Fintype.card P * L ≤ 2 * QuotaCheck.number M := by
  have hl : 0 < L := quota.symm ▸ Nat.div_pos hk (by omega)
  let w (p : P) (l : R) := if l ∈ E p then ‖charged p l‖ else 0
  have pos (p : P) (l : R) : 0 ≤ w p l := by
    unfold w
    split <;> simp
  refine QuotaCheck.select E L B hl w pos d hd ?_ cap
  intro p T ht small
  have f : ∑ l ∈ E p \ T, w p l = ∑ l ∈ E p \ T, ‖charged p l‖ :=
    sum_congr rfl fun l hl' => if_pos (mem_sdiff.mp hl').1
  rw [f]
  exact survive (witness p) hl quota T ht small

#print axioms survive
#print axioms certificate
end DirectionCheck
