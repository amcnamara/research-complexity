import Agreement

/-! The zero-probe obstruction is local at three labels. -/
namespace ZeroProbes
open Residual Pointers Agreement Finset
open scoped Classical
noncomputable section
variable {t : ℕ} {V : Type}

theorem plus {i : Fin t} {x y : Input t} (hx : SingleRow i x) (hy : SingleRow i y) :
    SingleRow i (x+y) := by
  intro l e
  simp [(hx l e).1, (hx l e).2, (hy l e).1, (hy l e).2]

theorem two (i j : Fin t) (ij : i ≠ j) (F : W → Q) (a b : Tag t) :
    ∃ x : Input t, SingleRow i x ∧
      ∀ z : Tag t, z j = a j ∨ z j = b j → readAt x z i = F (z j) := by
  let base : Input t := (fun l => if l = i then F (a j) else 0, 0)
  have hs : SingleRow i base := by intro l hl; simp [base, hl]
  have const (z : Tag t) : readAt base z i = F (a j) := by simp [base, readAt]
  by_cases h : b j = a j
  · refine ⟨base,hs,?_⟩
    intro z hz
    simp [h] at hz
    rw [const,hz]
  obtain ⟨k,hk⟩ := Function.ne_iff.mp h
  refine ⟨base + change i j k a (F (b j) - F (a j)), plus hs (sparse _ _ _ _ _), ?_⟩
  intro z hz
  rw [read_add, const, change_read i j ij]
  rcases hz with e | e <;> simp [e,hk]

theorem three (i j : Fin t) (ij : i ≠ j) (F : W → Q) (a b c : Tag t) :
    ∃ x : Input t, SingleRow i x ∧ ∀ z ∈ ({a,b,c} : Finset (Tag t)),
      readAt x z i = F (z j) := by
  obtain ⟨x,hx,h⟩ := two i j ij F a b
  by_cases e : c j = a j ∨ c j = b j
  · refine ⟨x,hx,?_⟩
    intro z hz
    apply h
    simp only [mem_insert,mem_singleton] at hz
    rcases hz with rfl | rfl | rfl <;> simp_all
  simp only [not_or] at e
  obtain ⟨k,hk⟩ := Function.ne_iff.mp e.1
  obtain ⟨n,hn⟩ := Function.ne_iff.mp e.2
  obtain ⟨y,hy,ha,hb,hc⟩ :=
    separate a b c i j j k n ij ij hk hn (F (c j) - readAt x c i)
  refine ⟨x+y,plus hx hy,?_⟩
  intro z hz
  rw [read_add]
  simp only [mem_insert,mem_singleton] at hz
  rcases hz with rfl | rfl | rfl
  · rw [ha,Pi.zero_apply,add_zero,h _ (Or.inl rfl)]
  · rw [hb,Pi.zero_apply,add_zero,h _ (Or.inr rfl)]
  · rw [hc,add_sub_cancel]

def F (z : W) : Q := if z = (fun _ => false) then (0,1) else 0
def G (z : W) : Q := if z = (fun _ => false) then 0 else (0,1)

def fictitious (i j : Fin t) (z : Tag t) : Input t :=
  (fun l => if l = i then F (z j) else if l = j then G (z i) else 0, 0)

theorem invalid (i j : Fin t) (ij : i ≠ j) (z : Tag t) :
    ¬ Valid (fictitious i j z) z := by
  intro h
  have a := h i
  have b := h j
  have nz : ((0,1) : Q) ≠ 0 := by decide
  by_cases e : z i = (fun _ => false) <;> by_cases d : z j = (fun _ => false) <;>
    simp [readAt,fictitious,Ne.symm ij,e,d,F,G,nz] at a b

theorem realize (i j : Fin t) (ij : i ≠ j) (a b c : Tag t) :
    ∃ x : Input t, ∀ z ∈ ({a,b,c} : Finset (Tag t)),
      readAt x z = readAt (fictitious i j z) z := by
  obtain ⟨x,hx,h⟩ := three i j ij F a b c
  obtain ⟨y,hy,g⟩ := three j i (Ne.symm ij) G a b c
  refine ⟨x+y,?_⟩
  intro z hz
  funext l
  by_cases e : l = i
  · subst l
    rw [other _ _ _ hy ij,h _ hz]
    simp [fictitious,readAt]
  by_cases d : l = j
  · subst l
    rw [add_comm,other _ _ _ hx e,g _ hz]
    simp [fictitious,readAt,e]
  rw [other _ _ _ hy d]
  simp [readAt,fictitious,e,d,(hx l e).1,(hx l e).2]

variable (s p : Pointer V t) (tag : V → Tag t)

theorem at_zero {R : Log V t} (h : Budget tag 0 s R) (v : V) (x y : Input t)
    (e : readAt x (tag v) = readAt y (tag v)) : s v y = s v x := by
  have empty : R v x = ∅ := card_eq_zero.mp (Nat.eq_zero_of_le_zero (h v x).1)
  exact ((h v x).2 y e (by simp [empty])).2

def simulated (i j : Fin t) (v : V) (_ : Input t) :=
  s v (fictitious i j (tag v))

variable [Fintype V]

theorem reproduce {R T : Log V t} (hs : Budget tag 0 s R) (hp : Budget tag 0 p T)
    (i j : Fin t) (ij : i ≠ j) (v : V) :
    ∃ x, ¬ Valid x (tag v) ∧
      flow (simulated s tag i j) (simulated p tag i j) 0 v = flow s p x v := by
  let fv := fun u => fictitious i j (tag u)
  let a := (p v (fv v)).getD v
  let b := (s v (fv v)).getD v
  obtain ⟨x,h⟩ := realize i j ij (tag v) (tag a) (tag b)
  have hv : readAt x (tag v) = readAt (fv v) (tag v) := h _ (by simp)
  refine ⟨x, ?_, ?_⟩
  · unfold Valid
    rw [hv]
    exact invalid i j ij (tag v)
  have pv := at_zero p tag hp v _ _ hv
  have sv := at_zero s tag hs v _ _ hv
  apply sum_congr rfl
  intro u _
  apply sum_congr rfl
  intro bit _
  cases bit
  · change -(if s v (fv v) = some u ∧ p u (fv u) = some v then (1:ℤ) else 0) =
      -(if s v x = some u ∧ p u x = some v then (1:ℤ) else 0)
    by_cases e : s v (fv v) = some u
    · have hu : b = u := by simp [b,e]
      have eq := at_zero p tag hp u x (fv u) (h _ (by simp [hu]))
      rw [eq,sv]
    · simp [← sv,e]
  · change (if s u (fv u) = some v ∧ p v (fv v) = some u then (1:ℤ) else 0) =
      (if s u x = some v ∧ p v x = some u then (1:ℤ) else 0)
    by_cases e : p v (fv v) = some u
    · have hu : a = u := by simp [a,e]
      have eq := at_zero s tag hs u x (fv u) (h _ (by simp [hu]))
      rw [eq,pv]
    · simp [← pv,e]

theorem impossible {R T : Log V t} (hs : Budget tag 0 s R) (hp : Budget tag 0 p T)
    (root : V) (hroot : ∀ x, flow s p x root = -1)
    (decode : ∀ x v, v ≠ root → flow s p x v ≠ 0 → Valid x (tag v))
    (ht : 2 ≤ t) : False := by
  let i : Fin t := ⟨0,by omega⟩
  let j : Fin t := ⟨1,by omega⟩
  have ij : i ≠ j := by simp [i,j]
  let ss := simulated s tag i j
  let pp := simulated p tag i j
  have atRoot : flow ss pp 0 root = -1 := by
    obtain ⟨x,_,e⟩ := reproduce s p tag hs hp i j ij root
    exact e.trans (hroot x)
  have noOther (v : V) (ne : v ≠ root) (nz : flow ss pp 0 v ≠ 0) : False := by
    obtain ⟨x,hu,e⟩ := reproduce s p tag hs hp i j ij v
    exact hu (decode x v ne (fun h => nz (e.trans h)))
  have bad := balance ss pp tag root 0 atRoot
    (fun v ne nz => False.elim (noOther v ne nz))
  have zero (v : V) : mask tag root 0 v * flow ss pp 0 v = 0 := by
    by_cases e : v = root
    · simp [e,mask]
    have h : flow ss pp 0 v = 0 := Classical.byContradiction (noOther v e)
    rw [h,mul_zero]
  simp [zero] at bad

#print axioms ZeroProbes.impossible
end
end ZeroProbes
