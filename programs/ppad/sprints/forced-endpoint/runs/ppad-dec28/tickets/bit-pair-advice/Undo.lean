import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Abstract conditional certificates. All facts at a position include
   its raw answer. A matching fact contains the mate, and each footprint
   includes both ends. "load" is zero for graph and untrusted positions. -/
namespace Conditional

variable {X V : Type} [DecidableEq X]

structure Patch (X V : Type) where
  pos : Finset X
  val : X → V

def Extends (f g : Patch X V) : Prop :=
  f.pos ⊆ g.pos ∧ ∀ x ∈ f.pos, g.val x = f.val x

def Agree (f g : Patch X V) : Prop :=
  ∀ x ∈ f.pos, x ∈ g.pos → f.val x = g.val x

def merge (f g : Patch X V) : Patch X V :=
  ⟨f.pos ∪ g.pos, fun x => if x ∈ f.pos then f.val x else g.val x⟩

theorem merge_left (f g : Patch X V) : Extends f (merge f g) := by
  exact ⟨Finset.subset_union_left, fun x hx => if_pos hx⟩

theorem merge_right {f g : Patch X V} (h : Agree f g) :
    Extends g (merge f g) := by
  refine ⟨Finset.subset_union_right, ?_⟩
  intro x hx
  by_cases hf : x ∈ f.pos
  · exact (if_pos hf).trans (h x hf hx)
  · exact if_neg hf

omit [DecidableEq X] in
theorem chain {f g k : Patch X V} (a : Extends f g) (b : Extends g k) :
    Extends f k :=
  ⟨a.1.trans b.1, fun x hx => (b.2 x (a.1 hx)).trans (a.2 x hx)⟩

structure Rules (X V : Type) [DecidableEq X] where
  val : X → V
  load : X → ℕ
  legal : Patch X V → Prop
  compatible : ∀ f g, legal f → legal g → Agree f g → legal (merge f g)
  proves : X → V → Patch X V → Prop
  stable : ∀ {x v f g}, Extends f g → proves x v f → proves x v g

variable (r : Rules X V)

def Ready (A : Finset X) (f : Patch X V) : Prop :=
  r.legal f ∧
  (∀ x ∈ f.pos, x ∈ A → f.val x = r.val x) ∧
  ∀ x ∈ f.pos, x ∉ A → 0 < r.load x → r.proves x (f.val x) f

def cost (A : Finset X) (f : Patch X V) : ℕ :=
  f.pos.card + ∑ x ∈ f.pos ∩ A, r.load x

theorem merge_cost (A : Finset X) (f g : Patch X V) :
    cost r A (merge f g) ≤ cost r A f + cost r A g := by
  have h := Finset.sum_union_inter (s₁ := f.pos ∩ A) (s₂ := g.pos ∩ A) (f := r.load)
  have hc := Finset.card_union_le f.pos g.pos
  unfold cost merge
  simp only [Finset.union_inter_distrib_right]
  omega

theorem refund {A : Finset X} {x : X} {f : Patch X V} (hx : x ∉ A) (use : x ∈ f.pos) :
    cost r (insert x A) f = cost r A f + r.load x := by
  have sets : f.pos ∩ insert x A = insert x (f.pos ∩ A) := by
    ext i
    by_cases hi : i = x
    · subst i; simp [use]
    · simp [hi]
  unfold cost
  rw [sets, Finset.sum_insert (by simp [hx])]
  omega

def Supply (B : ℕ) (A : Finset X) (x : X) : Prop :=
  0 < r.load x → ∃ option : Fin B → Patch X V,
    (∀ i, Ready r A (option i) ∧ cost r A (option i) ≤ r.load x ∧
                    r.proves x (r.val x) (option i)) ∧
    (∀ i j y, y ∈ (option i).pos → y ∈ (option j).pos → y ∉ A → i = j)

theorem avoid {B : ℕ} {A : Finset X} {x : X} (pool : Supply r B A x)
    (req : 0 < r.load x) (F : Finset X) (small : F.card < B) :
    ∃ g, Ready r A g ∧ cost r A g ≤ r.load x ∧ r.proves x (r.val x) g ∧
      ∀ y ∈ F, y ∈ g.pos → y ∈ A := by
  obtain ⟨p, good, disjoint⟩ := pool req
  by_contra bad
  have hit : ∀ i, ∃ y : F, y.val ∈ (p i).pos ∧ y.val ∉ A := by
    intro i
    by_contra no
    refine bad ⟨p i, (good i).1, (good i).2.1, (good i).2.2, ?_⟩
    intro y hy hp
    by_contra h
    exact no ⟨⟨y, hy⟩, hp, h⟩
  choose y hy using hit
  have inj : Function.Injective y := by
    intro i j eq
    have once := (hy i).1
    rw [eq] at once
    exact disjoint i j (y j).val once (hy j).1 (hy j).2
  have bound := Fintype.card_le_of_injective y inj
  simp only [Fintype.card_fin, Fintype.card_coe] at bound
  omega



/-- Removing a default may require seeing a witness. Its allocated load
pays for a whole conditional proof, including future commitments. -/
theorem undo_one {B : ℕ} {A : Finset X} {x : X} {f : Patch X V}
    (hx : x ∉ A) (pool : Supply r B A x) (hf : Ready r (insert x A) f)
    (small : cost r (insert x A) f < B) :
    ∃ g, Extends f g ∧ Ready r A g ∧ cost r A g ≤ cost r (insert x A) f := by
  have free : ∀ y ∈ f.pos, y ∈ A → f.val y = r.val y :=
    fun y hy ha => hf.2.1 y hy (Finset.mem_insert_of_mem ha)
  by_cases need : x ∈ f.pos ∧ 0 < r.load x
  · have n : f.pos.card < B := by unfold cost at small; omega
    obtain ⟨p, hp, budget, witness, safe⟩ := avoid r pool need.2 _ n
    have agree : Agree f p := fun y hy hz =>
      (free y hy (safe y hy hz)).trans (hp.2.1 y hz (safe y hy hz)).symm
    have e := merge_left f p
    have e' := merge_right agree
    refine ⟨merge f p, e, ⟨r.compatible f p hf.1 hp.1 agree, ?_, ?_⟩, ?_⟩
    · intro y hy ha
      rcases Finset.mem_union.mp hy with h | h
      · exact (e.2 y h).trans (free y h ha)
      · exact (e'.2 y h).trans (hp.2.1 y h ha)
    · intro y hy ha load
      rcases Finset.mem_union.mp hy with h | h
      · rw [e.2 y h]
        by_cases eq : y = x
        · subst y
          rw [hf.2.1 x h (Finset.mem_insert_self x A)]
          exact r.stable e' witness
        · exact r.stable e (hf.2.2 y h (by simp [ha, eq]) load)
      · rw [e'.2 y h]
        exact r.stable e' (hp.2.2 y h ha load)
    · rw [refund r hx need.1]
      exact (merge_cost r A f p).trans (Nat.add_le_add_left budget _)
  · refine ⟨f, ⟨Finset.Subset.refl _, fun _ _ => rfl⟩, ⟨hf.1, free, ?_⟩, ?_⟩
    · intro y hy ha load
      have ne : y ≠ x := by
        intro he; subst y; exact need ⟨hy, load⟩
      exact hf.2.2 y hy (by simp [ha, ne]) load
    · unfold cost
      apply Nat.add_le_add_left
      apply Finset.sum_le_sum_of_subset
      intro y hy
      have mem := Finset.mem_inter.mp hy
      exact Finset.mem_inter.mpr ⟨mem.1, Finset.mem_insert_of_mem mem.2⟩

inductive Prepared (B : ℕ) : Finset X → Finset X → Prop
  | same (A) : Prepared B A A
  | add {A D x} : Prepared B A D → x ∉ D → Supply r B D x → Prepared B A (insert x D)

theorem undo {B : ℕ} {A D : Finset X} (history : Prepared r B A D)
    {f : Patch X V} (ok : Ready r D f) (small : cost r D f < B) :
    ∃ g, Extends f g ∧ Ready r A g ∧ cost r A g ≤ cost r D f := by
  induction history generalizing f with
  | same => exact ⟨f, ⟨Finset.Subset.refl _, fun _ _ => rfl⟩, ok, le_rfl⟩
  | add _ hx pool ih =>
    obtain ⟨p, e, hp, c⟩ := undo_one r hx pool ok small
    obtain ⟨g, e', hg, c'⟩ := ih hp (c.trans_lt small)
    exact ⟨g, chain e e', hg, c'.trans c⟩

/-- All prefix defaults were prepared. A set in D minus A which hits every
old certificate must strictly reduce the maximum residual footprint.
No monotonicity of the predicate Ready in the defaults is assumed. -/
theorem decrease {A D : Finset X} {B W m : ℕ} (history : Prepared r B A D)
    (sub : A ⊆ D) (small : W < B) (z : X) (v : V)
    (prior : ∀ g, Ready r A g → cost r A g ≤ W → r.proves z v g →
      (g.pos \ A).card ≤ m ∧ ∃ y ∈ g.pos, y ∈ D ∧ y ∉ A)
    {f : Patch X V} (ok : Ready r D f) (cap : cost r D f ≤ W)
    (proof : r.proves z v f) :
    (f.pos \ D).card < m := by
  obtain ⟨g, e, hg, c⟩ := undo r history ok (cap.trans_lt small)
  obtain ⟨prev, y, hy, yd, ya⟩ := prior g hg (c.trans cap) (r.stable e proof)
  refine lt_of_lt_of_le (Finset.card_lt_card ?_) prev
  constructor
  · intro i hi
    obtain ⟨a, b⟩ := Finset.mem_sdiff.mp hi
    exact Finset.mem_sdiff.mpr ⟨e.1 a, fun h => b (sub h)⟩
  · intro back
    have h := back (Finset.mem_sdiff.mpr ⟨hy, ya⟩)
    exact (Finset.mem_sdiff.mp h).2 yd

/-- Packing or a cheap set of positions to prepare next.
Applies separately to the footprints for each answer. -/
theorem pack_or_hit
    (family : Finset X → Prop) (W : ℕ)
    (bound : ∀ f, family f → f.card ≤ W) (B : ℕ) :
    (∃ p : Fin B → Finset X, (∀ i, family (p i)) ∧
       ∀ i j y, y ∈ p i → y ∈ p j → i = j) ∨
    (∃ K : Finset X, K.card ≤ B * W ∧ ∀ f, family f → ∃ y ∈ f, y ∈ K) := by
  classical
  induction B with
  | zero =>
    left
    exact ⟨Fin.elim0, fun i => Fin.elim0 i, fun i => Fin.elim0 i⟩
  | succ b ih =>
    rcases ih with ⟨p, yes, sep⟩ | ⟨K, hk, hit⟩
    · let s := Finset.univ.biUnion p
      by_cases h : ∀ f, family f → ∃ y ∈ f, y ∈ s
      · right
        refine ⟨s, ?_, h⟩
        calc
          _ ≤ ∑ i, (p i).card := Finset.card_biUnion_le
          _ ≤ ∑ _i : Fin b, W := Finset.sum_le_sum (fun i _ => bound _ (yes i))
          _ ≤ (b+1)*W := by simp [Nat.succ_mul]
      · push_neg at h
        obtain ⟨f, hf, apart⟩ := h
        left
        refine ⟨Fin.cases f p, ?_, ?_⟩
        · intro i
          cases i using Fin.cases with
          | zero => exact hf
          | succ j => exact yes j
        · intro i j y
          cases i using Fin.cases <;> cases j using Fin.cases <;> simp
          · intro a b
            exact (apart y a (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, b⟩)).elim
          · intro a b
            exact apart y b (Finset.mem_biUnion.mpr ⟨_, Finset.mem_univ _, a⟩)
          · intro a b
            exact sep _ _ _ a b
    · right
      exact ⟨K, hk.trans (Nat.mul_le_mul_right _ (by omega)), hit⟩

#print axioms avoid
#print axioms undo
#print axioms decrease
#print axioms pack_or_hit
end Conditional
