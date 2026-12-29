import Std

/- Synthetic two-input graph. The field x is zero-based, extended by zeros
   outside the n printed positions. Both proposals force that extension. -/
namespace ShallowLabels

structure Vertex (n : Nat) where
  colour : Bool
  x : Nat → Bool
  y : Fin n → Bool
  low : Bool
  high : Bool
  guard : Bool

variable {n : Nat} (f : Fin n → Nat) (k : Fin n) (j : Nat)

def prefixBits (t : Nat) (i : Nat) := decide (i < t)

def grow (n : Nat) (x : Nat → Bool) (i : Nat) : Bool :=
  if i < n then decide (i = 0) || x (i-1) || x i else false

def shrink (n : Nat) (x : Nat → Bool) (i : Nat) : Bool :=
  if i+1 < n then x (i+1) else false

def forward (a : Vertex n) : Vertex n where
  colour := a.low
  x := grow n a.x
  y := fun i => a.x (f i - 2)
  low := a.x (j-3)
  high := a.x (j-1)
  guard := a.y k && !a.guard

def backward (b : Vertex n) : Vertex n where
  colour := b.high
  x := shrink n b.x
  y := fun i => b.x (f i)
  low := b.x (j-1)
  high := b.x (j+1)
  guard := b.guard

def stage (t : Nat) : Vertex n where
  colour := decide (j ≤ t)
  x := prefixBits t
  y := fun i => decide (f i ≤ t)
  low := decide (j-1 ≤ t)
  high := decide (j+1 ≤ t)
  guard := false

private theorem first_zero (x : Nat → Bool) (r : Nat) (hr : x r = false) :
    ∃ t ≤ r, x t = false ∧ ∀ l < t, x l = true := by
  induction r using Nat.strongRecOn with
  | ind r ih =>
    by_cases ok : ∀ l < r, x l = true
    · exact ⟨r, Nat.le_refl _, hr, ok⟩
    · simp at ok
      obtain ⟨i, hi, hx⟩ := ok
      obtain ⟨t, ht, h⟩ := ih i hi hx
      exact ⟨t, by omega, h⟩

theorem prefix_of_reciprocal (hn : 0 < n) (x : Nat → Bool)
    (h : shrink n (grow n x) = x) : ∃ t < n, x = prefixBits t := by
  have endBit : x (n-1) = false := by
    have v := congrFun h (n-1)
    simpa [shrink, show ¬(n-1+1 < n) by omega] using v.symm
  have step (r : Nat) (hr : x r = false) : x (r+1) = false := by
    by_cases inside : r+1 < n
    · have v := congrFun h r
      simpa [shrink, grow, inside, hr] using v
    · have v := congrFun h (r+1)
      simpa [shrink, show ¬(r+1+1 < n) by omega] using v.symm
  obtain ⟨t, ht, z, early⟩ := first_zero x (n-1) endBit
  have late (i : Nat) (hi : t ≤ i) : x i = false := by
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hi
    induction d with
    | zero => exact z
    | succ i ih => exact step (t+i) (ih (by omega))
  refine ⟨t, by omega, ?_⟩
  funext i
  by_cases hi : i < t
  · simp [prefixBits, hi, early i hi]
  · simp [prefixBits, hi, late i (by omega)]

private theorem grow_prefix {t : Nat} (ht : t < n) :
    grow n (prefixBits t) = prefixBits (t+1) := by
  funext i
  by_cases hi : i < n
  · apply Bool.eq_iff_iff.mpr
    simp [grow, prefixBits, hi]
    omega
  · simp [grow, prefixBits, hi, show ¬ (i < t+1) by omega]

private theorem shrink_prefix {t : Nat} (ht : t < n) :
    shrink n (prefixBits (t+1)) = prefixBits t := by
  funext i
  by_cases hi : i+1 < n
  · simp [shrink, prefixBits, hi]
  · simp [shrink, prefixBits, hi, show ¬ (i < t) by omega]

private theorem projection (a : Vertex n) {t : Nat} (ht : t < n)
    (hx : a.x = prefixBits t) (hj : 3 ≤ j) :
    backward f j (forward f k j a) =
      { stage f j t with guard := a.y k && !a.guard } := by
  simp only [backward, forward, hx, grow_prefix ht, shrink_prefix ht, stage,
    Vertex.mk.injEq]
  simp [prefixBits, funext_iff]
  exact ⟨by omega, fun _ => by omega, by omega, by omega⟩

private theorem forward_stage (hf : ∀ i, 3 ≤ f i ∧ f i + 2 ≤ n)
    (hj : 3 ≤ j) {t : Nat} (ht : t < f k) :
    forward f k j (stage f j t) = stage f j (t+1) := by
  have tn : t < n := by have := hf k; omega
  simp only [forward, stage, grow_prefix tn, Vertex.mk.injEq]
  simp [prefixBits, funext_iff, Nat.not_le.mpr ht]
  exact ⟨by omega, fun i => by have := hf i; omega, by omega, by omega⟩

private theorem guard_fixed (y g : Bool) (h : (y && !g) = g) :
    y = false ∧ g = false := by
  cases y <;> cases g <;> simp_all

theorem mutual_iff (hf : ∀ i, 3 ≤ f i ∧ f i + 2 ≤ n)
    (hj : 3 ≤ j) (a b : Vertex n) :
    forward f k j a = b ∧ backward f j b = a ↔
      ∃ t < f k, a = stage f j t ∧ b = stage f j (t+1) := by
  have fn := hf k
  constructor
  · rintro ⟨rfl, h⟩
    have xeq := congrArg Vertex.x h
    obtain ⟨t, ht, hx⟩ := prefix_of_reciprocal (n := n) (by omega) a.x xeq
    have g := congrArg Vertex.guard h
    have hg : (a.y k && !a.guard) = a.guard := g
    obtain ⟨hy, zero⟩ := guard_fixed _ _ hg
    rw [projection f k j a ht hx hj, zero, hy] at h
    change stage f j t = a at h
    rw [← h] at hy
    have stop : t < f k := by simpa [stage] using hy
    exact ⟨t, stop, h.symm, h ▸ forward_stage f k j hf hj stop⟩
  · rintro ⟨t, stop, rfl, rfl⟩
    have hs := forward_stage f k j hf hj stop
    refine ⟨hs, ?_⟩
    rw [← hs, projection f k j _ (t := t) (by omega) rfl hj]
    simp [stage, Nat.not_le.mpr stop]

def zeroVertex (n : Nat) : Vertex n :=
  ⟨false, fun _ => false, fun _ => false, false, false, false⟩

theorem source (hf : ∀ i, 3 ≤ f i ∧ f i + 2 ≤ n) (hj : 3 ≤ j) :
    stage f j 0 = zeroVertex n ∧ backward f j (zeroVertex n) = zeroVertex n := by
  have h : ∀ i, ¬ f i ≤ 0 := fun i => by have := hf i; omega
  simp [stage, zeroVertex, prefixBits, backward, shrink, h, funext_iff,
    show ¬ j ≤ 0 by omega, show ¬ j - 1 ≤ 0 by omega]

private theorem inj {s t : Nat} (he : stage f j s = stage f j t) : s = t := by
  have a := congrFun (congrArg Vertex.x he) s
  have b := congrFun (congrArg Vertex.x he) t
  simp [stage, prefixBits] at a b
  omega

def edge (a b : Vertex n) := forward f k j a = b ∧ backward f j b = a

theorem answer (hf : ∀ i, 3 ≤ f i ∧ f i + 2 ≤ n)
    (hj : 3 ≤ j) (v : Vertex n) :
    (v ≠ zeroVertex n ∧
      (((∃ w, edge f k j v w) ∧ ¬ ∃ u, edge f k j u v) ∨
       ((∃ u, edge f k j u v) ∧ ¬ ∃ w, edge f k j v w))) ↔
    v = stage f j (f k) := by
  have e := mutual_iff f k j hf hj
  have h0 := (source f j hf hj).1
  have fk := hf k
  unfold edge
  constructor
  · rintro ⟨nz, (⟨⟨w, hw⟩, hi⟩ | ⟨⟨u, hu⟩, ho⟩)⟩
    · obtain ⟨t, ht, hv, _⟩ := (e v w).mp hw
      cases t with
      | zero => exact (nz (hv.trans h0)).elim
      | succ t =>
        exact (hi ⟨stage f j t, (e _ _).mpr ⟨t, by omega, rfl, hv⟩⟩).elim
    · obtain ⟨t, ht, _, hv⟩ := (e u v).mp hu
      by_cases he : t+1 = f k
      · exact he ▸ hv
      · exact (ho ⟨stage f j (t+2), (e _ _).mpr ⟨t+1, by omega, hv, rfl⟩⟩).elim
  · rintro rfl
    constructor
    · intro h
      have := inj f j (h.trans h0.symm)
      omega
    · right
      refine ⟨⟨stage f j (f k-1), (e _ _).mpr ⟨f k-1, by omega, rfl, ?_⟩⟩, ?_⟩
      · rw [show f k-1+1 = f k by omega]
      · rintro ⟨w, hw⟩
        obtain ⟨t, ht, hv, _⟩ := (e _ _).mp hw
        have := inj f j hv
        omega

theorem profiles (g : Fin n → Nat)
    (hf : ∀ i, 3 ≤ f i ∧ f i + 2 ≤ n) (hg : ∀ i, 3 ≤ g i ∧ g i + 2 ≤ n)
    (h : ∀ i r, 3 ≤ r → r + 2 ≤ n →
      (stage f r (f i)).colour = (stage g r (g i)).colour) : f = g := by
  funext i
  have a := h i (f i) (hf i).1 (hf i).2
  have b := h i (g i) (hg i).1 (hg i).2
  simp [stage] at a b
  omega

#print axioms source
#print axioms mutual_iff
#print axioms answer
#print axioms profiles
end ShallowLabels
