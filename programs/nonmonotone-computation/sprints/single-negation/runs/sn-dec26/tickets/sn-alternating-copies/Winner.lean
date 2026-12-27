import Interval
import OuterFunctions

/- Integrate the supervisor's winning-list theorem at the pin in formal.py
   with the costed positive circuits of Interval.lean. -/
namespace Alternating

variable {X C I : Type}

theorem branchCost (s k : Nat) (ne : 0 < s) :
    k + (s*(k+1)-1) + 1 ≤ (s+1)*(k+1)-1 := by
  have hb : 0 < s*(k+1) := Nat.mul_pos ne (Nat.succ_pos k)
  rw [Nat.succ_mul]
  omega

theorem listCost (k : Nat) (A : X → Gate C) (prices : ∀ i, Cost (inputs C) k (A i))
    (s : List X) :
    Cost (inputs C) (s.length*(k+1)-1) (fun z => ∀ i ∈ s, A i z) ∧
    Cost (inputs C) (s.length*(k+1)-1) (fun z => ∃ i ∈ s, A i z) := by
  induction s with
  | nil =>
    simp
    constructor
    · exact raise (free (Or.inl ⟨True,rfl⟩)) (Nat.zero_le _)
    exact raise (free (Or.inl ⟨False,rfl⟩)) (Nat.zero_le _)
  | cons i s ih =>
    by_cases e : s = []
    · subst s
      simp [prices]
    have le := branchCost s.length k (List.length_pos_iff.mpr e)
    have both := raise (pricedGate (prices i) ih.1 true) le
    have either := raise (pricedGate (prices i) ih.2 false) le
    constructor
    · simpa [combine] using both
    simpa [combine] using either

/-- The lists need only dominate the false words and lie below the true
    ones, respectively. Taking the two sets of extrema is enough. -/
theorem winner {l : List I} {u v : Gate I} {a b c d h : Nat}
    {p q : Tri C → Word I} {g : Wire (Tri C)} {f : Gate C}
    (W : List {w // ¬f w}) (D : List {y // f y})
    (cw : ∀ x, ¬f x → ∃ w ∈ W, sub x w.val)
    (cd : ∀ x, f x → ∃ y ∈ D, sub y.val x)
    (lw : W.length < 2^h) (ld : D.length < 2^h)
    (middle : ∀ w y z, ¬f w → f y → (g (w,y,z) ↔ f z))
    (start : ∀ x y, f y → (g (x,y,bot C) ↔ f x))
    (finish : ∀ w y, ¬f w → (g (w,y,top C) ↔ f y))
    (pr : Proofs l u v a b p q g)
    (full : ∀ i, i ∈ l) (price : a+b+1+d = l.length)
    (hp : Bank (triple C) c p)
    (hu : Cost (inputs I) c u) (hv : Cost (inputs I) c v) :
    Cost (inputs C) (max (c+2^d) (h*(2*c+1)-1)) f := by
  classical
  let L : {y // f y} → Gate C := fun y x => u (p (x,y.val,bot C))
  let H : {w // ¬f w} → Gate C := fun w x => dual v (p (w.val,x,top C))
  by_cases miss : ∃ w y, L y w.val ∧ ¬H w y.val
  · obtain ⟨w,y,lo,hi⟩ := miss
    have hit := between pr full price (w.val,y.val,bot C) (w.val,y.val,top C)
      (fun t => w.property ((start _ _ y.property).mp t))
      ((finish _ _ w.property).mpr y.property) lo hi (fun z => (w.val,y.val,z))
      f (fun z => middle _ _ z w.property y.property)
      (restrictBank hp _ _ id (fixedFree w.val) (fixedFree y.val) variableFree)
      (fun _ => ⟨bankUp hp (fun _ => id) (fun _ => id) (fun _ h => False.elim h),
        bankUp hp (fun _ => id) (fun _ => id) (fun _ _ => trivial)⟩)
    exact raise hit.2 (Nat.le_max_left _ _)
  let r := fun (w : {x // ¬f x}) (y : {x // f x}) => decide (L y w.val)
  rcases OuterFunctions.covers r W D h h lw ld with ⟨s,len,hit⟩ | ⟨s,len,hit⟩
  · have cheap : ∀ y, Cost (inputs C) (2*c) (L y) := by
      intro y
      rw [Nat.two_mul]
      exact compose (restrictBank hp id _ _ variableFree (fixedFree y.val)
        (fixedFree (bot C))) hu
    have eq : (fun x => ∀ y ∈ s, L y x) = f := by
      funext x
      refine propext ⟨fun pass => Classical.byContradiction ?_,?_⟩
      · intro no
        obtain ⟨w,m,le⟩ := cw x no
        obtain ⟨y,i,zero⟩ := hit w m
        have bad : ¬L y w.val := by simpa [r] using zero
        exact bad (gateUp (cheap y) le (pass y i))
      · exact fun t y _ => accepts pr hu _ ((start _ _ y.property).mpr t)
    have a' := (listCost (2*c) L cheap s).1
    rw [eq] at a'
    exact raise a' (Nat.le_trans (Nat.sub_le_sub_right
      (Nat.mul_le_mul_right (2*c+1) len) 1) (Nat.le_max_right _ _))
  · have cheap : ∀ w, Cost (inputs C) (2*c) (H w) := by
      intro w
      rw [Nat.two_mul]
      exact compose (restrictBank hp _ id _ (fixedFree w.val)
        variableFree (fixedFree (top C))) (dualCost hv)
    have eq : (fun x => ∃ w ∈ s, H w x) = f := by
      funext x
      refine propext ⟨?_,?_⟩
      · rintro ⟨w,_,pass⟩
        exact Classical.byContradiction (fun no =>
          rejects pr hv (w.val,x,top C) (fun t => no ((finish _ _ w.property).mp t)) pass)
      · intro yes
        obtain ⟨y,m,le⟩ := cd x yes
        obtain ⟨w,i,one⟩ := hit y m
        have low : L y w.val := by simpa [r] using one
        have high : H w y.val := Classical.byContradiction fun no => miss ⟨w,y,low,no⟩
        exact ⟨w,i,gateUp (cheap w) le high⟩
    have a' := (listCost (2*c) H cheap s).2
    rw [eq] at a'
    exact raise a' (Nat.le_trans (Nat.sub_le_sub_right
      (Nat.mul_le_mul_right (2*c+1) len) 1) (Nat.le_max_right _ _))

#print axioms listCost
#print axioms winner
end Alternating
