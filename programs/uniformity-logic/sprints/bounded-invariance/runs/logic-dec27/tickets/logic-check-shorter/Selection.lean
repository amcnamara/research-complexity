import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Fintype.Pi

/-!
Select tables whose answers depend only on signs, letters and order type.
The finite thinning argument is proved here. Its size bound is existential
and no part of the decision algorithm constructs the large input to thinning.
-/
namespace ShortSelection
open Finset

abbrev SeqN := ℕ → ℕ

structure Inc (r n : ℕ) (x : SeqN) : Prop where
  bound : ∀ i, i < r → x i < n
  lt : ∀ i j, i < j → j < r → x i < x j

def vec (r : ℕ) (x : SeqN) : Fin r → ℕ := fun i => x i.val

def push {α : Type} (a : α) (s : ℕ → α) : ℕ → α
  | 0 => a
  | i+1 => s i

variable {r m n : ℕ} {x y : SeqN}

lemma Inc.comp (h : Inc m n x) (g : Inc r m y) : Inc r n (x ∘ y) :=
  ⟨fun i hi => h.bound _ (g.bound i hi),
   fun i j lt hj => h.lt _ _ (g.lt i j lt hj) (g.bound j hj)⟩

lemma Inc.tail (h : Inc (r+1) (n+1) x) :
    Inc r n (fun i => x (i+1) - 1) := by
  have pos (j : ℕ) (hj : j < r) : 0 < x (j+1) :=
    Nat.lt_of_le_of_lt (Nat.zero_le _) (h.lt 0 _ (by omega) (by omega))
  constructor
  · intro i hi
    have := h.bound (i+1) (by omega)
    have := pos i hi
    omega
  · intro i j hij hj
    have := pos i (by omega)
    have := h.lt (i+1) (j+1) (by omega) (by omega)
    omega

lemma Inc.drop (h : Inc (r+1) (n+1) x) (p : x 0 ≠ 0) :
    Inc (r+1) n (fun i => x i - 1) := by
  have pos (i : ℕ) (hi : i < r+1) : 0 < x i := by
    cases i with
    | zero => omega
    | succ i => exact Nat.lt_of_le_of_lt (Nat.zero_le _) (h.lt 0 _ (by omega) hi)
  constructor
  · intro i hi
    have := h.bound i hi
    have := pos i hi
    omega
  · intro i j hij hj
    have := h.lt i j hij hj
    have := pos i (by omega)
    omega

lemma Inc.front (h : Inc m n x) :
    Inc (m+1) (n+1) (push 0 (Nat.succ ∘ x)) := by
  constructor
  · rintro (_|i) hi
    · exact Nat.zero_lt_succ _
    · exact Nat.succ_lt_succ (h.bound i (by omega))
  · rintro (_|i) (_|j) hij hj
    · omega
    · exact Nat.zero_lt_succ _
    · omega
    · exact Nat.succ_lt_succ (h.lt i j (by omega) (by omega))

variable {C : Type}

def Ramsey (C : Type) (r : ℕ) :=
  ∀ k, ∃ N, ∀ f : (Fin r → ℕ) → C,
    ∃ x : SeqN, Inc k N x ∧ ∃ c, ∀ z, Inc r k z → f (vec r (x ∘ z)) = c

-- First make the colour depend just on the least selected index.
lemma thin [Nonempty C] (hr : Ramsey C r) (k : ℕ) :
    ∃ N, ∀ f : (Fin (r+1) → ℕ) → C,
      ∃ x : SeqN, Inc k N x ∧ ∃ c : ℕ → C, ∀ z, Inc (r+1) k z →
        f (vec (r+1) (x ∘ z)) = c (z 0) := by
  induction k with
  | zero =>
    obtain ⟨c⟩ := ‹Nonempty C›
    refine ⟨0, fun _ => ⟨id, ⟨by simp, by simp⟩, fun _ => c, ?_⟩⟩
    exact fun z h => False.elim (Nat.not_lt_zero _ (h.bound 0 (by omega)))
  | succ k ih =>
    obtain ⟨m, hm⟩ := ih
    obtain ⟨n, hn⟩ := hr m
    refine ⟨n+1, fun f => ?_⟩
    let first : (Fin r → ℕ) → C :=
      fun a => f (Fin.cons (α := fun _ => ℕ) 0 (fun i => a i + 1))
    obtain ⟨x, hx, a, ha⟩ := hn first
    let later : (Fin (r+1) → ℕ) → C := fun b => f (Nat.succ ∘ x ∘ b)
    obtain ⟨y, hy, b, hb⟩ := hm later
    let w := push 0 (Nat.succ ∘ x ∘ y)
    refine ⟨w, (hx.comp hy).front, push a b, ?_⟩
    intro z hz
    by_cases h : z 0 = 0
    · rw [h, push, ← ha _ (hy.comp hz.tail)]
      unfold first
      apply congrArg f
      funext i
      cases i using Fin.cases with
      | zero => simp [vec, w, h, push]
      | succ j =>
        have p := hz.lt 0 (j.val+1) (by omega) (by omega)
        have e : z (j.val+1) = z (j.val+1) - 1 + 1 := by omega
        simp only [vec, Function.comp_apply, Fin.val_succ, Fin.cons_succ]
        exact congrArg w e
    · have p (i : Fin (r+1)) : z i.val = z i.val - 1 + 1 := by
        by_cases e : i.val = 0
        · rw [e]; omega
        · have := hz.lt 0 i.val (by omega) i.isLt
          omega
      rw [show push a b (z 0) = b (z 0 - 1) by
            cases he : z 0 with
            | zero => contradiction
            | succ i => rfl]
      refine Eq.trans ?_ (hb _ (hz.drop h))
      apply congrArg f
      funext i
      exact congrArg w (p i)

lemma pigeon [Finite C] [Nonempty C] (k : ℕ) :
    ∃ m, ∀ c : ℕ → C, ∃ x : SeqN, Inc k m x ∧ ∃ a, ∀ j < k, c (x j) = a := by
  classical
  letI := Fintype.ofFinite C
  let m := Fintype.card C * k
  refine ⟨m, fun c => ?_⟩
  obtain ⟨a, _, ha⟩ := exists_le_card_fiber_of_mul_le_card_of_maps_to
    (s := range m) (t := univ) (f := c) (n := k)
    (fun _ _ => mem_univ _) univ_nonempty (by simp [m])
  let s := (range m).filter fun i => c i = a
  let x := fun j => if hj : j < k then s.orderEmbOfCardLe ha ⟨j,hj⟩ else 0
  have h (j : ℕ) (hj : j < k) : x j < m ∧ c (x j) = a := by
    have ok := s.orderEmbOfCardLe_mem ha ⟨j,hj⟩
    rw [show x j = _ from dif_pos hj]
    simpa [s] using ok
  refine ⟨x, ⟨fun j hj => (h j hj).1, ?_⟩, a, fun j hj => (h j hj).2⟩
  intro i j hij hj
  simp only [x, dif_pos (Nat.lt_trans hij hj), dif_pos hj]
  exact (s.orderEmbOfCardLe ha).strictMono (show (⟨i,_⟩ : Fin k) < ⟨j,_⟩ from hij)

theorem selection (C : Type) [Finite C] [Nonempty C] (r : ℕ) : Ramsey C r := by
  induction r with
  | zero =>
    intro k
    refine ⟨k, fun f => ⟨id, ⟨by simp, fun _ _ hij _ => hij⟩, f Fin.elim0, fun _ _ => ?_⟩⟩
    apply congrArg f
    funext j
    exact j.elim0
  | succ r ih =>
    intro k
    obtain ⟨m, hm⟩ := pigeon (C := C) k
    obtain ⟨N, hn⟩ := thin ih m
    refine ⟨N, fun f => ?_⟩
    obtain ⟨x, hx, c, hc⟩ := hn f
    obtain ⟨y, hy, a, ha⟩ := hm c
    exact ⟨x ∘ y, hx.comp hy, a,
      fun z hz => (hc _ (hy.comp hz)).trans (ha _ (hz.bound 0 (by omega)))⟩

-- A single four-coordinate colour records all queries, allowing repeated
-- coordinates and all permutations of the inputs. Reserve three last
-- positions so any nonempty shorter list can be extended to length four.
def extend (t k : ℕ) (z : SeqN) (i : ℕ) := if i < t then z i else k + (i-t)

lemma padded {t k : ℕ} (ht : 0 < t) (h : Inc t k x) :
    Inc 4 (k+3) (extend t k x) := by
  constructor
  · intro i hi
    unfold extend
    split
    · next h' => have := h.bound i h'; omega
    · omega
  · intro i j hij hj
    unfold extend
    split <;> split
    · exact h.lt i j hij (by assumption)
    · have := h.bound i (by assumption)
      omega
    · omega
    · omega

abbrev Rank := Fin 4 → Fin 4
abbrev Query (K : Type) := (Fin 4 → ℕ) → K → Prop

def Described {K : Type} (Q : Query K) (x : SeqN) (k : ℕ) :=
  ∃ rule : Rank → K → Prop,
    ∀ t, 0 < t → t ≤ 4 → ∀ z, Inc t k z →
    ∀ rank : Rank, (∀ i, (rank i).val < t) →
    Q (fun i => x (z (rank i).val)) = rule rank

theorem four (K : Type) [Finite K] (k : ℕ) :
    ∃ N, ∀ Q : Query K, ∃ x, Inc k N x ∧ Described Q x k := by
  classical
  letI := Fintype.ofFinite K
  obtain ⟨m, hm⟩ := selection (Rank → K → Prop) 4 (k+3)
  refine ⟨m, fun Q => ?_⟩
  let colour := fun (a : Fin 4 → ℕ) (r : Rank) => Q (a ∘ r)
  obtain ⟨x, hx, rule, hr⟩ := hm colour
  have h : Inc k m x :=
    ⟨fun i hi => hx.bound i (by omega), fun i j h hj => hx.lt i j h (by omega)⟩
  refine ⟨x, h, rule, ?_⟩
  intro t ht _ z hz rank valid
  refine Eq.trans ?_ (congrFun (hr _ (padded ht hz)) rank)
  unfold colour
  apply congrArg Q
  funext i
  simp [vec, extend, valid i]

-- Positions come in pairs of views. Keys contain signs, letters, and
-- one of five Boolean questions. Unused slots can repeat earlier ones.
abbrev Key (A : Type) := (Fin 4 → Bool) × (Fin 4 → A) × Fin 5

variable {V A : Type}

def only (P : V → Prop) (x : V) : Prop := P x ∧ ∀ y, P y → y = x

def lookup (L : V → ℕ → Bool → A) (E : V → V → Prop) : Query (Key A) :=
  fun p key =>
    let s := key.1
    let a := key.2.1
    let atPos := fun i x => L x (p i) (s i) = a i
    let left := fun x => atPos 0 x ∧ atPos 1 x
    let right := fun x => atPos 2 x ∧ atPos 3 x
    match key.2.2 with
    | 0 => ∃ x, left x
    | 1 => ∃ x y, left x ∧ left y ∧ x ≠ y
    | 2 => ∃ x, only left x ∧ atPos 2 x
    | 3 => ∃ x, only left x ∧ only right x
    | 4 => ∃ x y, only left x ∧ only right y ∧ E x y

def restrictViews (L : V → ℕ → Bool → A) (x : SeqN) :=
  fun v i => L v (x i)

-- No vertex was discarded. In particular, unique-pair tests and all
-- aliased points are unchanged even if the selected roots have twins.
theorem restriction (L : V → ℕ → Bool → A) (E : V → V → Prop) (x : SeqN)
    (p : Fin 4 → ℕ) :
    lookup (restrictViews L x) E p = lookup L E (x ∘ p) := rfl

theorem compress (A : Type) [Finite A] (k : ℕ) :
    ∃ N, ∀ (V : Type) (L : V → ℕ → Bool → A) (E : V → V → Prop),
    ∃ x, Inc k N x ∧ Described (lookup (restrictViews L x) E) id k := by
  classical
  letI := Fintype.ofFinite A
  obtain ⟨N, h⟩ := four (Key A) k
  refine ⟨N, fun V L E => ?_⟩
  obtain ⟨x, hx, rule, hr⟩ := h (lookup L E)
  refine ⟨x, hx, rule, ?_⟩
  intro t ht bound z hz rank valid
  rw [restriction]
  exact hr t ht bound z hz rank valid

#print axioms selection
#print axioms four
#print axioms restriction
#print axioms compress
end ShortSelection
