import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card

/-!
Packing short vertex cuts with a per-block input cap.
A route is represented by its vertex set, including both endpoints.
The graph-specific premise is a short deficit-one cut after deleting inputs.
-/

namespace CappedReview
open Finset

variable {X Z V : Type*} [Fintype X] [Fintype Z] [DecidableEq X] [DecidableEq Z]

def load (block : X → Z) (U : Finset X) (z : Z) : ℕ :=
  (U.filter fun x => block x = z).card

def banned (block : X → Z) (U : Finset X) (t R : ℕ) : Finset X :=
  univ.filter fun x => x ∈ U ∨ t - R + 1 ≤ load block U (block x)

def cuts (route : X → Finset V → Prop) (U : Finset X) (C : Finset V) : Prop :=
  ∀ x ∈ U, ∀ p, route x p → ∃ v ∈ C, v ∈ p

omit [Fintype X] [DecidableEq X] in
private theorem total (block : X → Z) (U : Finset X) :
    U.card = ∑ z, load block U z :=
  card_eq_sum_card_fiberwise (f := block) (t := univ) (fun x _ => mem_univ (block x))

/-- An unsaturated block loses only previously selected inputs. A saturated
block loses all its inputs. The same budget covers both kinds together. -/
theorem banned_cost (block : X → Z) (U : Finset X) {B t R : ℕ}
    (cap : ∀ z, load block univ z ≤ B) (rt : R ≤ t) (tb : t ≤ B) (pos : 0 < R) :
    (banned block U t R).card * (t - R + 1) ≤ U.card * B := by
  rw [total block (banned block U t R), total block U, sum_mul, sum_mul]
  refine sum_le_sum (fun z _ => ?_)
  by_cases full : t - R + 1 ≤ load block U z
  · have bound : load block (banned block U t R) z ≤ B := by
      apply le_trans _ (cap z)
      exact card_le_card (filter_subset_filter _ (subset_univ _))
    exact (Nat.mul_le_mul bound full).trans (le_of_eq (Nat.mul_comm _ _))
  · have bound : load block (banned block U t R) z ≤ load block U z := by
      apply card_le_card
      intro x hx
      obtain ⟨hb, e⟩ := mem_filter.mp hx
      have h := (mem_filter.mp hb).2
      rw [e] at h
      exact mem_filter.mpr ⟨h.resolve_right full, e⟩
    exact Nat.mul_le_mul bound (by omega)

/-- The same route relation is used at every round. The cuts can overlap,
but the input sets must be disjoint. -/
theorem pack (block : X → Z) (route : X → Finset V → Prop) {B t R K : ℕ}
    (cap : ∀ z, load block univ z ≤ B) (rt : R ≤ t) (tb : t ≤ B) (pos : 0 < R)
    (short : ∀ F : Finset X, F.card * (t - R + 1) ≤ R * (K - 1) * B →
      ∃ A : Finset X, ∃ C : Finset V, Disjoint F A ∧ A.card ≤ R ∧
        C.card < A.card ∧ cuts route A C) :
    ∃ U : Finset X, ∃ H : Finset V, U.card ≤ R * K ∧
      (∀ z, load block U z ≤ t) ∧ H.card + K ≤ U.card ∧ cuts route U H := by
  classical
  suffices steps : ∀ j, j ≤ K →
      ∃ U : Finset X, ∃ H : Finset V, U.card ≤ R * j ∧
        (∀ z, load block U z ≤ t) ∧ H.card + j ≤ U.card ∧ cuts route U H from
    steps K le_rfl
  intro j
  induction j with
  | zero =>
    intro _
    exact ⟨∅, ∅, by simp [load, cuts]⟩
  | succ j ih =>
    intro hj
    obtain ⟨U, H, hu, hl, hd, hc⟩ := ih (by omega)
    have bud := (banned_cost block U cap rt tb pos).trans
      (Nat.mul_le_mul_right B (hu.trans (Nat.mul_le_mul_left R (show j ≤ K - 1 by omega))))
    obtain ⟨A, C, dis, ha, hcA, c⟩ := short _ bud
    have separate : Disjoint U A := by
      refine disjoint_left.mpr (fun {x} hx => disjoint_left.mp dis ?_)
      exact mem_filter.mpr ⟨mem_univ _, Or.inl hx⟩
    refine ⟨U ∪ A, H ∪ C, ?_, ?_, ?_, ?_⟩
    · rw [card_union_of_disjoint separate, Nat.mul_succ]
      exact Nat.add_le_add hu ha
    · intro z
      unfold load
      rw [filter_union]
      apply (card_union_le _ _).trans
      by_cases hh : t - R + 1 ≤ load block U z
      · have empty : A.filter (fun x => block x = z) = ∅ := by
          ext x
          apply iff_of_false _ (by simp)
          intro hx
          obtain ⟨hA, e⟩ := mem_filter.mp hx
          apply disjoint_left.mp dis _ hA
          exact mem_filter.mpr ⟨mem_univ _, Or.inr (by rw [e]; exact hh)⟩
        rw [empty, card_empty, Nat.add_zero]
        exact hl z
      · have few := (card_filter_le A (fun x => block x = z)).trans ha
        unfold load at hh
        omega
    · rw [card_union_of_disjoint separate]
      have overlap := card_union_le H C
      omega
    · intro x hx p hp
      rcases mem_union.mp hx with xu | xa
      · obtain ⟨v, hv, hvp⟩ := hc x xu p hp
        exact ⟨v, mem_union_left _ hv, hvp⟩
      · obtain ⟨v, hv, hvp⟩ := c x xa p hp
        exact ⟨v, mem_union_right _ hv, hvp⟩

#print axioms CappedReview.banned_cost
#print axioms CappedReview.pack

/-- The slot count when s gates survive. There are p occupied gate forks,
q terminal representatives, u other gate forks and h nonfork gates.
Exactly e of the other representatives have two outgoing arcs. -/
theorem forkBudget {M s S D p q u h e many : ℕ}
    (gates : s = p + u + h) (original : s ≤ S) (term : q ≤ D)
    (sources : M = q + e + many)
    (slots : p + q + h + 2*u + 2*e + 3*many ≤ 2*s + D) :
    3*M + (u+D) ≤ e + (S + 4*D) := by
  omega

/-- Clear the two positive denominators first. Here d is the block
threshold, w is the walk length minus one, and P is the numerator of
the deletion budget. -/
theorem residualBudget {N F n S D d w P : ℕ} (pos : 0 < d)
    (size : F ≤ N) (ban : F*d ≤ P)
    (budget : ((S+4*D+1)*w + n*N)*d + 3*P*w ≤ 3*N*w*d) :
    (S+4*D+1)*w + n*N ≤ 3*(N-F)*w := by
  have charge : 3*F*w*d ≤ 3*P*w := by
    rw [Nat.mul_right_comm (3*F) w d, Nat.mul_assoc 3 F d]
    exact Nat.mul_le_mul_right w (Nat.mul_le_mul_left 3 ban)
  have hb := (Nat.add_le_add_left charge (((S+4*D+1)*w + n*N)*d)).trans budget
  rw [← Nat.add_mul] at hb
  have base := Nat.le_of_mul_le_mul_right hb pos
  have balance : 3*(N-F)*w + 3*F*w = 3*N*w := by
    rw [← Nat.add_mul, ← Nat.mul_add, Nat.sub_add_cancel size]
  omega

#print axioms CappedReview.forkBudget
#print axioms CappedReview.residualBudget

section Propagation

variable {A T : Type*} [DecidableEq V]

/-- Vertex sets of walks generated one arc at a time. -/
inductive walk (edge : V → V → Prop) (s : V) : V → Finset V → Prop where
  | here : walk edge s s {s}
  | next {v w p} : walk edge s v p → edge v w → walk edge s w (insert w p)

def routes (edge : V → V → Prop) (src : X → V) (term : T → V)
    (x : X) (p : Finset V) : Prop := ∃ t, walk edge (src x) (term t) p

omit [Fintype X] [DecidableEq X] in
private theorem diffPath (edge : V → V → Prop) (src : X → V) (I : Finset X)
    (rank : V → ℕ) (up : ∀ v w, edge v w → rank v < rank w)
    (a b : V → Bool)
    (step : ∀ v, a v ≠ b v → (∃ x ∈ I, src x = v) ∨ ∃ w, edge w v ∧ a w ≠ b w)
    (v : V) (diff : a v ≠ b v) :
    ∃ x ∈ I, ∃ p, walk edge (src x) v p ∧ ∀ w ∈ p, a w ≠ b w := by
  induction v using WellFounded.induction (measure rank).wf with
  | h v ih =>
    rcases step v diff with ⟨x, hx, rfl⟩ | ⟨w, hw, hd⟩
    · exact ⟨x, hx, {src x}, .here, by simpa only [mem_singleton, forall_eq] using diff⟩
    · obtain ⟨x, hx, p, path, hp⟩ := ih w (up w v hw) hd
      refine ⟨x, hx, insert v p, .next path hw, ?_⟩
      intro u hu
      rcases mem_insert.mp hu with rfl | hmem
      · exact diff
      · exact hp u hmem

omit [Fintype X] [DecidableEq X] in
/-- A indexes the assignments for a fixed complement. The local hypothesis
says that a changed value is either a free source or has a changed predecessor.
It applies to deterministic gates and copy terminals of any fan-in. -/
theorem imageBound [Fintype A] [Fintype T] [DecidableEq T]
    (edge : V → V → Prop) (src : X → V) (term : T → V)
    (rank : V → ℕ) (up : ∀ v w, edge v w → rank v < rank w)
    (I : Finset X) (C : Finset V) {K : ℕ}
    (sep : cuts (routes edge src term) I C) (deficit : C.card + K ≤ I.card)
    (value : A → V → Bool)
    (step : ∀ a b v, value a v ≠ value b v →
      (∃ x ∈ I, src x = v) ∨ ∃ w, edge w v ∧ value a w ≠ value b w) :
    (univ.image (fun a t => value a (term t))).card ≤ 2 ^ (I.card - K) := by
  classical
  let Y := univ.image (fun a t => value a (term t))
  have pre (y : ↥Y) : ∃ a, (fun t => value a (term t)) = y.val := by
    obtain ⟨a, _, eq⟩ := mem_image.mp y.property
    exact ⟨a, eq⟩
  choose pick hp using pre
  let code (y : ↥Y) (v : ↥C) := value (pick y) v.val
  have inj : Function.Injective code := by
    intro y z heq
    apply Subtype.ext
    rw [← hp y, ← hp z]
    funext t
    by_contra hdiff
    obtain ⟨x, hx, p, path, hall⟩ :=
      diffPath edge src I rank up _ _ (step (pick y) (pick z)) (term t) hdiff
    obtain ⟨v, hv, hmem⟩ := sep x hx p ⟨t, path⟩
    exact hall v hmem (congrFun heq ⟨v, hv⟩)
  have h := Fintype.card_le_of_injective code inj
  rw [Fintype.card_coe, Fintype.card_fun, Fintype.card_coe, Fintype.card_bool] at h
  exact h.trans (Nat.pow_le_pow_right (by decide) (by omega))

#print axioms CappedReview.imageBound


/-- Only the one-batch graph assertion is left as an input. The circuit and
the sets I,C are fixed before the complementary assignment is chosen. -/
theorem cappedImage [Fintype T] [DecidableEq T]
    (block : X → Z) (edge : V → V → Prop) (src : X → V) (term : T → V)
    (rank : V → ℕ) (up : ∀ v w, edge v w → rank v < rank w)
    (value : (X → Bool) → V → Bool) (bits : ∀ a x, value a (src x) = a x)
    (locality : ∀ a b v, value a v ≠ value b v →
      (∃ x, src x = v) ∨ ∃ w, edge w v ∧ value a w ≠ value b w)
    {N n B t R K S D w : ℕ} (inputs : Fintype.card X = N)
    (cap : ∀ z, load block univ z ≤ B) (rt : R ≤ t) (tb : t ≤ B) (pos : 0 < R)
    (budget : ((S+4*D+1)*w + n*N)*(t-R+1) + 3*(R*(K-1)*B)*w ≤ 3*N*w*(t-R+1))
    (batch : ∀ F : Finset X, (S+4*D+1)*w + n*N ≤ 3*(N-F.card)*w →
      ∃ A : Finset X, ∃ C : Finset V, Disjoint F A ∧ A.card ≤ R ∧
        C.card < A.card ∧ cuts (routes edge src term) A C) :
    ∃ I : Finset X, ∃ C : Finset V, I.card ≤ R*K ∧ (∀ z, load block I z ≤ t) ∧
      C.card + K ≤ I.card ∧ cuts (routes edge src term) I C ∧
      ∀ fixed : X → Bool, (univ.image (fun (a : X → Bool) u =>
        value (fun i => if i ∈ I then a i else fixed i) (term u))).card ≤ 2 ^ (I.card-K) := by
  have short (F : Finset X) (hf : F.card * (t-R+1) ≤ R*(K-1)*B) :=
    batch F (residualBudget (Nat.succ_pos _) ((card_le_univ F).trans_eq inputs) hf budget)
  obtain ⟨I, C, hi, hl, hd, hc⟩ :=
    pack block (routes edge src term) cap rt tb pos short
  refine ⟨I, C, hi, hl, hd, hc, ?_⟩
  intro fixed
  let patch (a : X → Bool) := fun i => if i ∈ I then a i else fixed i
  apply imageBound edge src term rank up I C hc hd (fun a => value (patch a))
  intro a b v h
  rcases locality (patch a) (patch b) v h with ⟨x, rfl⟩ | prev
  · by_cases hx : x ∈ I
    · exact Or.inl ⟨x, hx, rfl⟩
    · exact False.elim (h (by simp [bits, patch, hx]))
  · exact Or.inr prev

#print axioms CappedReview.cappedImage

end Propagation

end CappedReview
