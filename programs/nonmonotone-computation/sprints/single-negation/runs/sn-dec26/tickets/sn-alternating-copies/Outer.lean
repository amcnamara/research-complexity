import Interval

namespace Alternating

variable {X Y I C : Type}

noncomputable def mass (w : List X) (d : List Y) (p : X → Y → Prop) :=
  (w.map (fun x => count d (p x))).sum

theorem incMass (w : List X) (d : List Y) (p : X → Y → Prop) (y : Y) :
    mass w (y::d) p = mass w d p + count w (fun x => p x y) := by
  classical
  induction w with
  | nil => simp [mass,count,active]
  | cons x xs ih =>
    simp only [mass,List.map_cons,List.sum_cons,count,active,List.filter_cons] at ih ⊢
    by_cases e : p x y <;> simp [e] at ih ⊢ <;> omega

theorem transpose (w : List X) (d : List Y) (p : X → Y → Prop) :
    mass w d p = mass d w (fun y x => p x y) := by
  induction w with
  | nil =>
    induction d with
    | nil => rfl
    | cons _ _ h => simp [mass,count,active] at h ⊢; exact h
  | cons x xs ih =>
    rw [incMass,←ih]
    simp [mass,Nat.add_comm]

theorem coveredCount (d : List Y) (p q : Y → Prop)
    (cover : ∀ y ∈ d, p y → ¬q y) : count d p + count d q ≤ d.length := by
  classical
  induction d with
  | nil => simp [count,active]
  | cons y ys ih =>
    have h := ih (fun i m => cover i (by simp [m]))
    have hit := cover y (by simp)
    simp only [count,active,List.filter_cons] at h ⊢
    by_cases hp : p y <;> by_cases hq : q y <;> simp_all <;> omega

theorem coveredMass (w : List X) (d : List Y) (p q : X → Y → Prop)
    (cover : ∀ x ∈ w, ∀ y ∈ d, p x y → ¬q x y) :
    mass w d p + mass w d q ≤ w.length * d.length := by
  induction w with
  | nil => simp [mass]
  | cons x xs ih =>
    have first := coveredCount d _ _ (cover x (by simp))
    have rest := ih (fun i m => cover i (by simp [m]))
    simp only [mass,List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul] at rest ⊢
    omega

theorem heavyMass (w : List X) (d : List Y) (p : X → Y → Prop)
    (big : ∀ x ∈ w, d.length < 2 * count d (p x)) :
    w.length * (d.length+1) ≤ 2 * mass w d p := by
  induction w with
  | nil => simp [mass]
  | cons x xs ih =>
    have first := big x (by simp)
    have rest := ih (fun i m => big i (by simp [m]))
    simp only [mass,List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul] at rest ⊢
    omega

/-- p and q are the predicates for surviving the column or row test. -/
theorem halve (w : List X) (d : List Y) (p q : X → Y → Prop)
    (positive : 0 < w.length * d.length)
    (cover : ∀ x ∈ w, ∀ y ∈ d, p x y → ¬q x y) :
    (∃ y ∈ d, 2 * count w (fun x => p x y) ≤ w.length) ∨
    (∃ x ∈ w, 2 * count d (q x) ≤ d.length) := by
  classical
  apply Classical.byContradiction
  intro bad
  have a := heavyMass d w (fun y x => p x y)
    (fun y m => Nat.lt_of_not_ge fun e => bad (.inl ⟨y,m,e⟩))
  have b := heavyMass w d q (fun x m => Nat.lt_of_not_ge fun e => bad (.inr ⟨x,m,e⟩))
  have c := coveredMass w d p q cover
  rw [←transpose w d p,Nat.mul_succ,Nat.mul_comm d.length w.length] at a
  rw [Nat.mul_succ] at b
  have := Nat.pos_of_mul_pos_left positive
  omega

theorem memberActive (xs : List X) (p : X → Prop) (x : X) :
    x ∈ active xs p ↔ x ∈ xs ∧ p x := by
  classical
  simp [active]

theorem peel (f : Gate C) (L H : Word C → Gate C) (k : Nat)
    (left : ∀ u, f u → Cost (inputs C) k (L u) ∧ ∀ x, f x → L u x)
    (right : ∀ w, ¬f w → Cost (inputs C) k (H w) ∧ ∀ x, ¬f x → ¬H w x)
    (cover : ∀ w u, ¬f w → f u → L u w → H w u)
    (r : Nat) (W D : List (Word C))
    (falseW : ∀ x ∈ W, ¬f x) (trueD : ∀ x ∈ D, f x)
    (bound : W.length * D.length < 2^r) :
    ∃ h, Cost (inputs C) (r*(k+1)) h ∧
      (∀ x ∈ W, ¬h x) ∧ (∀ x ∈ D, h x) := by
  classical
  induction r generalizing W D with
  | zero =>
    by_cases ew : W = []
    · exact ⟨fun _ => True,raise (free (Or.inl ⟨True,rfl⟩)) (Nat.zero_le _),
        by simp [ew],fun _ _ => trivial⟩
    by_cases ed : D = []
    · exact ⟨fun _ => False,raise (free (Or.inl ⟨False,rfl⟩)) (Nat.zero_le _),
        fun _ _ => id,by simp [ed]⟩
    have pos := Nat.mul_pos (List.length_pos_iff.mpr ew) (List.length_pos_iff.mpr ed)
    simp at bound
    omega
  | succ r ih =>
    by_cases ew : W = []
    · exact ⟨fun _ => True,raise (free (Or.inl ⟨True,rfl⟩)) (Nat.zero_le _),
        by simp [ew],fun _ _ => trivial⟩
    by_cases ed : D = []
    · exact ⟨fun _ => False,raise (free (Or.inl ⟨False,rfl⟩)) (Nat.zero_le _),
        fun _ _ => id,by simp [ed]⟩
    have pos := Nat.mul_pos (List.length_pos_iff.mpr ew) (List.length_pos_iff.mpr ed)
    rw [Nat.pow_succ] at bound
    rcases halve W D (fun w u => L u w) (fun w u => ¬H w u) pos
      (fun w hw u hu pass reject => reject (cover w u (falseW w hw) (trueD u hu) pass))
      with ⟨u,mem,half⟩ | ⟨w,mem,half⟩
    · have shrink := Nat.mul_le_mul_right D.length half
      rw [Nat.mul_assoc] at shrink
      unfold count at shrink
      obtain ⟨h,b,n,y⟩ := ih (active W (fun x => L u x)) D
        (fun x hx => falseW x ((memberActive _ _ _).mp hx).1) trueD (by omega)
      obtain ⟨price,all⟩ := left u (trueD _ mem)
      refine ⟨_,raise (pricedGate price b true) ?_,?_,?_⟩
      · rw [Nat.succ_mul]; omega
      · intro x hx pass
        change L u x ∧ h x at pass
        exact n x ((memberActive _ _ _).mpr ⟨hx,pass.1⟩) pass.2
      · exact fun x hx => ⟨all x (trueD x hx),y x hx⟩
    · have shrink := Nat.mul_le_mul_left W.length half
      rw [←Nat.mul_assoc,Nat.mul_comm W.length 2,Nat.mul_assoc] at shrink
      unfold count at shrink
      obtain ⟨h,b,n,y⟩ := ih W (active D (fun u => ¬H w u))
        falseW (fun x hx => trueD x ((memberActive _ _ _).mp hx).1) (by omega)
      obtain ⟨price,none⟩ := right w (falseW _ mem)
      refine ⟨_,raise (pricedGate price b false) ?_,?_,?_⟩
      · rw [Nat.succ_mul]; omega
      · intro x hx pass
        change H w x ∨ h x at pass
        exact pass.elim (none _ (falseW x hx)) (n x hx)
      · intro x hx
        by_cases hit : H w x
        · exact Or.inl hit
        exact Or.inr (y x ((memberActive _ _ _).mpr ⟨hx,hit⟩))

/-- The only hypotheses on the grouped connective are the identities (9).
    The finite enumeration covers the raw cube at length n. -/
theorem grouped {l : List I} {u v : Gate I} {a b c d n : Nat}
    {p q : Tri C → Word I} {g : Wire (Tri C)} {f : Gate C}
    (all : List (Word C)) (enumAll : ∀ x, x ∈ all) (cap : all.length ≤ 2^n)
    (middle : ∀ w y z, ¬f w → f y → (g (w,y,z) ↔ f z))
    (start : ∀ x y, f y → (g (x,y,bot C) ↔ f x))
    (finish : ∀ w y, ¬f w → (g (w,y,top C) ↔ f y))
    (h : Proofs l u v a b p q g)
    (full : ∀ i, i ∈ l) (price : a+b+1+d = l.length)
    (hp : Bank (triple C) c p)
    (hu : Cost (inputs I) c u) (hv : Cost (inputs I) c v) :
    Cost (inputs C) (max (c+2^d) ((2*n+1)*(2*c+1))) f := by
  classical
  let L : Word C → Gate C := fun y w => u (p (w,y,bot C))
  let H : Word C → Gate C := fun w y => dual v (p (w,y,top C))
  by_cases miss : ∃ w y, ¬f w ∧ f y ∧ L y w ∧ ¬H w y
  · obtain ⟨w,y,nw,fy,lo,hi⟩ := miss
    have hit := between h full price (w,y,bot C) (w,y,top C)
      (fun t => nw ((start w y fy).mp t)) ((finish w y nw).mpr fy) lo hi
      (fun z => (w,y,z)) f (fun z => middle w y z nw fy)
      (restrictBank hp _ _ id (fixedFree w) (fixedFree y) variableFree)
      (fun _ => ⟨bankUp hp (fun _ => id) (fun _ => id) (fun _ h => False.elim h),
        bankUp hp (fun _ => id) (fun _ => id) (fun _ _ => trivial)⟩)
    exact raise hit.2 (Nat.le_max_left _ _)
  have left : ∀ y, f y → Cost (inputs C) (2*c) (L y) ∧ ∀ x, f x → L y x := by
    intro y fy
    rw [Nat.two_mul]
    exact ⟨compose (restrictBank hp id _ _ variableFree (fixedFree y)
      (fixedFree (bot C))) hu,fun x fx => accepts h hu _ ((start x y fy).mpr fx)⟩
  have right : ∀ w, ¬f w → Cost (inputs C) (2*c) (H w) ∧ ∀ x, ¬f x → ¬H w x := by
    intro w nw
    rw [Nat.two_mul]
    exact ⟨compose (restrictBank hp _ id _ (fixedFree w) variableFree
      (fixedFree (top C))) (dualCost hv),fun y ny =>
      rejects h hv _ (fun t => ny ((finish w y nw).mp t))⟩
  let W := active all (fun x => ¬f x)
  let D := active all f
  have bound : W.length * D.length < 2^(2*n+1) := by
    have bw : W.length ≤ 2^n := Nat.le_trans (List.length_filter_le _ _) cap
    have bd : D.length ≤ 2^n := Nat.le_trans (List.length_filter_le _ _) cap
    have small := Nat.mul_le_mul bw bd
    rw [←Nat.pow_add,←Nat.two_mul] at small
    rw [Nat.pow_succ]
    have := Nat.pow_pos (n := 2*n) (by decide : 0 < 2)
    omega
  obtain ⟨ans,priceOut,neg,pos⟩ := peel f L H (2*c) left right
    (fun w y nw fy hit => Classical.byContradiction (fun no => miss ⟨w,y,nw,fy,hit,no⟩))
    (2*n+1) W D (fun _ m => ((memberActive _ _ _).mp m).2)
    (fun _ m => ((memberActive _ _ _).mp m).2) bound
  have eq : ans = f := by
    funext x
    exact propext ⟨fun a' => Classical.byContradiction fun no =>
      neg x ((memberActive _ _ _).mpr ⟨enumAll x,no⟩) a',
      fun yes => pos x ((memberActive _ _ _).mpr ⟨enumAll x,yes⟩)⟩
  subst ans
  exact raise priceOut (Nat.le_max_right _ _)

#print axioms halve
#print axioms peel
#print axioms grouped
end Alternating
