import Mathlib.Data.Fintype.EquivFin
import Mathlib.Logic.Function.Iterate

/-! The moves only need to be injective on live cells. Extend either move
arbitrarily away from them. The last cell of a scan may itself be dead.
The segment stops *before* reentering a mark. -/
namespace SquareClock
open Function

variable {C : Type} {live : C → Prop} {step : C → C} {mark : C → Prop}
    {x y : C} {m n : ℕ}

structure Scan (live : C → Prop) (step : C → C) (mark : C → Prop)
    (x : C) (n : ℕ) : Prop where
  first : mark x
  before : ∀ j < n, live (step^[j] x)
  clear : ∀ j, 0 < j → j ≤ n → ¬mark (step^[j] x)

theorem Scan.shorten (s : Scan live step mark x (n+1)) :
    Scan live step mark x n :=
  ⟨s.first, fun j h => s.before j (by omega), fun j h u => s.clear j h (by omega)⟩

theorem Scan.cancel (inj : Set.InjOn step {x | live x})
    (s : Scan live step mark x m) (t : Scan live step mark y n)
    (eq : step^[m] x = step^[n] y) : x = y ∧ m = n := by
  induction m generalizing n with
  | zero =>
    cases n with
    | zero => exact ⟨eq, rfl⟩
    | succ n =>
      exact False.elim (t.clear _ (by omega) le_rfl (eq ▸ s.first))
  | succ m ih =>
    cases n with
    | zero =>
      exact False.elim (s.clear _ (by omega) le_rfl (eq.symm ▸ t.first))
    | succ n =>
      rw [iterate_succ_apply', iterate_succ_apply'] at eq
      have e := inj (s.before m (by omega)) (t.before n (by omega)) eq
      have a := ih s.shorten t.shorten e
      exact ⟨a.1, congrArg Nat.succ a.2⟩

theorem close [Finite C] (inj : Set.InjOn step {x | live x}) (start : mark x)
    (clean : ∀ j, Scan live step mark x j → live (step^[j] x)) :
    ∃ k, 0 < k ∧ mark (step^[k] x) ∧ ∀ j < k, Scan live step mark x j := by
  classical
  have reach (j : ℕ) (clear : ∀ l, 0 < l → l ≤ j → ¬mark (step^[l] x)) :
      Scan live step mark x j := by
    induction j with
    | zero => exact ⟨start, by simp, clear⟩
    | succ j ih =>
      have s := ih fun l a b => clear l a (by omega)
      refine ⟨start, ?_, clear⟩
      intro l hl
      by_cases e : l = j
      · subst l; exact clean j s
      exact s.before l (by omega)
  have existsNext : ∃ k, 0 < k ∧ mark (step^[k] x) := by
    by_contra no
    apply not_injective_infinite_finite (fun k => step^[k] x)
    intro m n e
    have s (j : ℕ) := reach j (fun l a _ b => no ⟨l, a, b⟩)
    exact (Scan.cancel inj (s m) (s n) e).2
  exact ⟨Nat.find existsNext, (Nat.find_spec existsNext).1, (Nat.find_spec existsNext).2,
    fun j hj => reach j (fun l hl u h => Nat.find_min existsNext (lt_of_le_of_lt u hj)
      ⟨hl, h⟩)⟩

variable {h v : C → C} {X Y : C → Prop}

def address (live : C → Prop) (h v : C → C) (X Y : C → Prop) (z a : C) : Prop :=
  ∃ b d, Scan live v Y z b ∧ Scan live h X (v^[b] z) d ∧ h^[d] (v^[b] z) = a

theorem owner (hi : Set.InjOn h {x | live x}) (vi : Set.InjOn v {x | live x})
    {z z' a : C} (p : address live h v X Y z a) (q : address live h v X Y z' a) :
    z = z' := by
  obtain ⟨b, d, u, r, e⟩ := p
  obtain ⟨b', d', u', r', e'⟩ := q
  exact (Scan.cancel vi u u' (Scan.cancel hi r r' (e.trans e'.symm)).1).1

theorem cleanCorner [Fintype C] (hi : Set.InjOn h {x | live x})
    (vi : Set.InjOn v {x | live x}) {corners dead : Finset C}
    (allDead : ∀ x, ¬live x → x ∈ dead) (many : dead.card < corners.card) :
    ∃ z ∈ corners, ∀ a, address live h v X Y z a → live a := by
  classical
  by_contra no
  have bad (z : corners) : ∃ a : dead, address live h v X Y z a.val := by
    by_contra none
    refine no ⟨z, z.property, fun a r => ?_⟩
    by_contra neg
    exact none ⟨⟨a, allDead a neg⟩, r⟩
  let f := fun z => Classical.choose (bad z)
  have inj : Injective f := by
    intro z z' eq
    have e : address live h v X Y z (f z).val := Classical.choose_spec (bad z)
    rw [eq] at e
    exact Subtype.ext (owner hi vi e (Classical.choose_spec (bad z')))
  have bound := Fintype.card_le_of_injective f inj
  rw [Fintype.card_coe, Fintype.card_coe] at bound
  omega

theorem rows [Finite C] (hi : Set.InjOn h {x | live x}) (vi : Set.InjOn v {x | live x})
    (keep : ∀ a, live a → X a → X (v a)) {z : C} (xz : X z) (yz : Y z)
    (good : ∀ a, address live h v X Y z a → live a) :
    ∃ u, 0 < u ∧ Y (v^[u] z) ∧ ∀ b < u, Scan live v Y z b ∧
      ∃ w, 0 < w ∧ X (h^[w] (v^[b] z)) ∧
        ∀ d < w, Scan live h X (v^[b] z) d ∧ live (h^[d] (v^[b] z)) := by
  have markX (b : ℕ) (s : Scan live v Y z b) : X (v^[b] z) := by
    induction b with
    | zero => exact xz
    | succ b ih =>
      rw [iterate_succ_apply']
      exact keep _ (s.before b (by omega)) (ih s.shorten)
  have horizontal (b : ℕ) (s : Scan live v Y z b) (d : ℕ)
      (r : Scan live h X (v^[b] z) d) : live (h^[d] (v^[b] z)) :=
    good _ ⟨b, d, s, r, rfl⟩
  have vertical (b : ℕ) (s : Scan live v Y z b) : live (v^[b] z) :=
    horizontal b s 0 ⟨markX b s, by simp, fun _ hj he => by omega⟩
  obtain ⟨u, hu, last, sv⟩ := close vi yz vertical
  refine ⟨u, hu, last, fun b hb => ⟨sv b hb, ?_⟩⟩
  obtain ⟨w, hw, edge, sh⟩ := close hi (markX b (sv b hb)) (horizontal b (sv b hb))
  exact ⟨w, hw, edge, fun d hd => ⟨sh d hd, horizontal b (sv b hb) d (sh d hd)⟩⟩

theorem surplus {n b i c d a : ℕ} (iso : 0 < i) (size : 2 ≤ c)
    (balanced : 2*b = n+i) (cap : 2*b + 2*c*d ≤ n + 3*a) : d < a := by
  have bound : 3*d ≤ 2*c*d := Nat.mul_le_mul_right d (by omega)
  omega

/-- Inside a live row, vertical displacement preserves every column address.
    Two extra mark checks also cover a boundary whose next cell is dead. -/
theorem seam (cm : ∀ a, live a → v (h a) = h (v a))
    (right : ∀ a, live a → (X (h (v a)) ↔ X (h a)))
    (top : ∀ a, live a → (Y (v (h a)) ↔ Y (v a)))
    (act : ∀ j < n, live (h^[j] x)) :
    (∀ j ≤ n, v (h^[j] x) = h^[j] (v x)) ∧
    (∀ j ≤ n, 0 < j → (X (h^[j] (v x)) ↔ X (h^[j] x))) ∧
    (∀ j ≤ n, Y (v (h^[j] x)) ↔ Y (v x)) := by
  have pos (j : ℕ) (hj : j ≤ n) : v (h^[j] x) = h^[j] (v x) := by
    induction j with
    | zero => rfl
    | succ j ih =>
      rw [iterate_succ_apply', cm _ (act j (by omega)), ih (by omega), iterate_succ_apply']
  refine ⟨pos, ?_, ?_⟩
  · intro j hj nz
    cases j with
    | zero => omega
    | succ j =>
      rw [iterate_succ_apply', ← pos j (by omega), iterate_succ_apply']
      exact right _ (act _ (by omega))
  · intro j hj
    induction j with
    | zero => rfl
    | succ j ih =>
      rw [iterate_succ_apply', top _ (act j (by omega)), ih (by omega)]

theorem sameWidth (pos : 0 < n) (next : 0 < m)
    (last : X (h^[n] x)) (last' : X (h^[m] (v x)))
    (clean : ∀ j < n, Scan live h X x j)
    (clean' : ∀ j < m, Scan live h X (v x) j)
    (same : ∀ j ≤ n, 0 < j → (X (h^[j] (v x)) ↔ X (h^[j] x))) : n = m := by
  rcases lt_trichotomy n m with lt | eq | gt
  · exact False.elim ((clean' n lt).clear n pos le_rfl ((same n le_rfl pos).mpr last))
  · exact eq
  · exact False.elim ((clean m gt).clear m next le_rfl ((same m gt.le next).mp last'))

#print axioms seam
#print axioms sameWidth
#print axioms surplus
#print axioms Scan.cancel
#print axioms close
#print axioms owner
#print axioms cleanCorner
#print axioms rows
end SquareClock
