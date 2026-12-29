import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- D indexes the actual domain, P input positions, I the moving templates,
   and J the shared templates. A and B are the two addressings of the
   moving templates, obtained from two choices of the matching. -/
namespace TemplateReplay
abbrev Wire (D : Type) := D → Bool
def ordinary (op a b : Bool) := if op then a || b else a && b

variable {D P I J : Type} (raw : P → Wire D)
  (gate : Bool → Wire D → Wire D → Wire D) (used : P → Prop) (clean : D → Prop)

/-- Derivations follow physical references. No cost is attached to the
    number of derivation branches. Clean rows see no earlier violation. -/
inductive Earlier : Wire D → Prop
  | const (v : Bool) : Earlier (fun _ => v)
  | pin (p : P) (h : used p) : Earlier (raw p)
  | neg {a} (ha : Earlier a) : Earlier (fun d => !(a d))
  | bin {a b} (op : Bool) (ha : Earlier a) (hb : Earlier b)
      (ok : ∀ d, clean d → gate op a b d = ordinary op (a d) (b d)) :
      Earlier (gate op a b)

variable {raw gate used clean}

theorem same {a : Wire D} (h : Earlier raw gate used clean a) {x y : D}
    (hx : clean x) (hy : clean y)
    (lits : ∀ p, used p → raw p x = raw p y) : a x = a y := by
  induction h with
  | const => rfl
  | pin p hp => exact lits p hp
  | neg _ ih => simp [ih]
  | bin op _ _ ok ia ib => rw [ok x hx, ok y hy, ia, ib]

def Agree (B : I → D) (C : J → D) (u v : Wire D) :=
  (∀ i, u (B i) = v (B i)) ∧ (∀ j, u (C j) = v (C j))

/-- Replicate the first error on the second family, unless the
    representative circuit already hit a moving template there. The
    shared rows are allowed to have arbitrary earlier errors. -/
theorem transfer {a b a' b' : Wire D} {op : Bool}
    (A B : I → D) (C : J → D) (t : I)
    (ha : Earlier raw gate used clean a) (hb : Earlier raw gate used clean b)
    (first : ∀ i, clean (A i))
    (lits : ∀ p, used p → ∀ i, raw p (A i) = raw p (B i))
    (ua : ∀ i, a (A i) = a' (B i)) (ub : ∀ i, b (A i) = b' (B i))
    (ca : ∀ j, a (C j) = a' (C j)) (cb : ∀ j, b (C j) = b' (C j))
    (loc : ∀ u v u' v', Agree B C u u' → Agree B C v v' →
        gate op u v (B t) = gate op u' v' (B t))
    (err : gate op a' b' (B t) ≠ ordinary op (a' (B t)) (b' (B t))) :
    (∃ i, ¬clean (B i)) ∨ gate op a b (B t) ≠ ordinary op (a (B t)) (b (B t)) := by
  by_cases early : ∃ i, ¬clean (B i)
  · exact Or.inl early
  have hy : ∀ i, clean (B i) := fun i => by
    by_contra ne
    exact early ⟨i,ne⟩
  have ax : Agree B C a a' := ⟨fun i =>
    (same ha (first i) (hy i) (fun p hp => lits p hp i)).symm.trans (ua i), ca⟩
  have bx : Agree B C b b' := ⟨fun i =>
    (same hb (first i) (hy i) (fun p hp => lits p hp i)).symm.trans (ub i), cb⟩
  right
  rw [loc a b a' b' ax bx, ax.1 t, bx.1 t]
  exact err

theorem capacity {M S : Type} [DecidableEq S] (family : Finset M)
    (signature : M → S) (hits : M → Finset M) (R : ℕ)
    (budget : ∀ x ∈ family, (hits x).card ≤ R)
    (covers : ∀ x ∈ family, ∀ y ∈ family, signature x = signature y → y ∈ hits x) :
    family.card ≤ (family.image signature).card * R := by
  have bound : ∀ c ∈ family.image signature,
      (family.filter (fun y => signature y = c)).card ≤ R := by
    intro c hc
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hc
    refine (Finset.card_le_card ?_).trans (budget x hx)
    intro y hy
    obtain ⟨mem,e⟩ := Finset.mem_filter.mp hy
    exact covers x hx y mem e.symm
  have h := Finset.sum_le_sum bound
  rw [← Finset.card_eq_sum_card_fiberwise (fun x hx => Finset.mem_image_of_mem signature hx)] at h
  simpa using h

#print axioms same
#print axioms transfer
#print axioms capacity
end TemplateReplay

/- Forest cuts for ordinary circuit redesign. Depth and rank are attached
   to original physical binary gates before each outgoing reset. -/
namespace SparseReset
variable {b h r : ℕ}

theorem cheap (depth : Fin b → ℕ) (pos : 0 < h) :
    ∃ c ∈ Finset.range h,
      (Finset.univ.filter (fun i => depth i % h = c)).card ≤ b / h := by
  have cover : (Finset.univ : Finset (Fin b)).toSet.MapsTo
      (fun i => depth i % h) (Finset.range h) :=
    fun i _ => Finset.mem_range.mpr (Nat.mod_lt _ pos)
  by_contra no
  have high : ∀ c ∈ Finset.range h,
      b / h + 1 ≤ (Finset.univ.filter (fun i => depth i % h = c)).card := by
    intro c hc
    exact Nat.lt_of_not_ge (fun low => no ⟨c,hc,low⟩)
  have cost := Finset.sum_le_sum high
  rw [← Finset.card_eq_sum_card_fiberwise cover] at cost
  have absurd : (b/h+1)*h ≤ b := by simpa [Nat.mul_comm] using cost
  have := (Nat.le_div_iff_mul_le pos).mpr absurd
  omega

def cap (h r n : ℕ) : ℕ :=
  if n % h ≤ r then h-r+n%h else n%h-r

theorem rise (hr : r < h) (n : ℕ) (neq : n%h ≠ r) :
    cap h r n + 1 ≤ cap h r (n+1) := by
  have bound := Nat.mod_lt n (by omega : 0 < h)
  have add : (n+1)%h = (n%h+1)%h := by
    rw [Nat.mod_add_mod]
  unfold cap
  rw [add]
  by_cases small : n%h+1 < h
  · rw [Nat.mod_eq_of_lt small]
    split <;> split <;> omega
  · have wraps : n%h+1 = h := by omega
    rw [wraps, Nat.mod_self]
    split <;> split <;> omega

theorem limited (hr : r < h) (depth rank : Fin b → ℕ)
    (step : ∀ i, rank i = 0 ∨ ∃ j, j < i ∧ depth i = depth j + 1 ∧
        rank i ≤ (if depth j % h = r then 0 else rank j) + 1)
    (i : Fin b) : rank i ≤ cap h r (depth i) := by
  rcases step i with zero | ⟨j,hj,d,le⟩
  · omega
  by_cases cut : depth j % h = r
  · rw [if_pos cut] at le
    unfold cap
    split <;> omega
  · rw [if_neg cut] at le
    have prev := limited hr depth rank step j
    rw [d]
    exact le.trans ((Nat.add_le_add_right prev 1).trans (rise hr _ cut))
termination_by i.val

theorem safe (hr : r < h) (depth rank : Fin b → ℕ)
    (step : ∀ i, rank i = 0 ∨ ∃ j, j < i ∧ depth i = depth j + 1 ∧
        rank i ≤ (if depth j % h = r then 0 else rank j) + 1)
    (i : Fin b) : rank i ≤ h := by
  have bound := Nat.mod_lt (depth i) (by omega : 0 < h)
  apply (limited hr depth rank step i).trans
  unfold cap
  split <;> omega

#print axioms cheap
#print axioms safe
end SparseReset
