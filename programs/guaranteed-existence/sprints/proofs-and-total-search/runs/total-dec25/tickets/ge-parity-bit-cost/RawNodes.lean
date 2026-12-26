import Neighborhood

/-! A raw probe here gives the whole pair at a column of a block row.
A bit probe is a special case. The added target is free. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t n q b H r d h : ℕ}

def unitVec (j : Index t) : Tag t :=
  fun a k => if (a,k) = j then 1 else 0

inductive Mixed (t : ℕ) : ℕ → ℕ → ℕ → Type
  | leaf {n q b} (v : Tag t) : Mixed t n q b
  | inspect {n q b} (i : Fin t) (j : Index t) (next : Pair → Mixed t n q b) :
      Mixed t n q (b+1)
  | row {n q b} (i : Fin t) (next : (Tag t →ₗ[K] Pair) → Mixed t n q b) :
      Mixed t n (q+1) b
  | observe {n q b} (v : Tag t) (next : View t → Mixed t n q b) : Mixed t (n+1) q b

def result : {n q b : ℕ} → Mixed t n q b → Blocks t → Tag t
  | _,_,_,.leaf v,_ => v
  | _,_,_,.inspect i j next,x => result (next (x i (unitVec j))) x
  | _,_,_,.row i next,x => result (next (x i)) x
  | _,_,_,.observe v next,x => result (next (reply (eraseSite t) v x)) x

variable {S : Submodule K (Tag t)} {T : Finset (Fin t)} {Q : Cells t} {A : Blocks t → Prop}

def addProbe (Q : Cells t) (i : Fin t) (j : Index t) : Cells t :=
  fun a => if a = i then insert j (Q a) else Q a

theorem addProbe_size (Q : Cells t) (i : Fin t) (j : Index t) :
    ∑ a, (addProbe Q i j a).card ≤ (∑ a, (Q a).card) + 1 := by
  have h (a) : (addProbe Q i j a).card ≤ (Q a).card + if i = a then 1 else 0 := by
    by_cases e : a = i
    · subst a; simpa [addProbe] using card_insert_le j (Q i)
    simp [addProbe,e,Ne.symm e]
  simpa [sum_add_distrib] using sum_le_sum (s := univ) (fun a _ => h a)

theorem fix_probe (stay : fixed S T Q A) (i : Fin t) (j : Index t) (c : Pair) :
    fixed S T (addProbe Q i j) (fun x => A x ∧ x i (unitVec j) = c) := by
  intro y rows kills x
  have incl (a) : coords (Q a) ≤ coords (addProbe Q i j a) := by
    intro u hu k ne
    exact hu k (fun h => ne (by unfold addProbe; split; exact mem_insert_of_mem h; exact h))
  have old := stay y rows
    (fun a z hz => kills a z ((sup_le_sup le_rfl (incl a)) hz)) x
  have mem : unitVec j ∈ coords (addProbe Q i j i) := by
    intro k ne
    have diff : k ≠ j := fun e => ne (by simp [addProbe,e])
    simp [unitVec,diff]
  have z := kills i _ ((le_sup_right : coords _ ≤ measured S i (addProbe Q i j i)) mem)
  simp only [Pi.add_apply,LinearMap.add_apply,old,z,add_zero]

theorem fix_row (stay : fixed S T Q A) (i : Fin t) (u : Tag t →ₗ[K] Pair) :
    fixed S (insert i T) Q (fun x => A x ∧ x i = u) := by
  intro y rows kills x
  have old := stay y (fun a ha => rows a (mem_insert_of_mem ha)) kills x
  simp only [Pi.add_apply,rows i (mem_insert_self _ _),add_zero,old]

theorem fix_residual (stay : fixed S T Q A) (v : Tag t) (u : View t) :
    fixed (enlarge S v) T Q (fun x => A x ∧ reply (eraseSite t) v x = u) := by
  intro y rows kills x
  have incl : S ≤ enlarge S v := le_sup_left
  have old := stay y rows
    (fun a z hz => kills a z ((sup_le_sup (Submodule.map_mono incl) le_rfl) hz)) x
  have mem : v ∈ enlarge S v :=
    (le_sup_right : Submodule.span K {v} ≤ enlarge S v) (Submodule.mem_span_singleton_self v)
  have z : reply (eraseSite t) v (x+y) = reply (eraseSite t) v x := by
    funext i
    have e := kills i _ ((le_sup_left :
      (enlarge S v).map (eraseSite t i) ≤ measured (enlarge S v) i (Q i)) ⟨_,mem,rfl⟩)
    simp [reply,e]
  simp only [old,z]

theorem first_entry {v w : Tag t} (old : ¬ near S H w) (new : near (enlarge S v) H w) :
    ∃ p : S × ↥(ball t H), w = (p.1.val+v)+p.2.val := by
  obtain ⟨u,hu,dist⟩ := new
  have ne : u ∉ S := fun m => old ⟨u,m,dist⟩
  obtain ⟨z,hz⟩ := in_coset hu ne
  refine ⟨(z,⟨w-u,dist⟩),?_⟩
  change w = z.val + v + (w-u)
  rw [← hz]; abel

theorem new_near (radius : 3 ≤ H) {ok : Rule t (Tag t)} (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (stay : fixed S T Q A) (rows : T.card ≤ r) (probes : ∑ i, (Q i).card ≤ d)
    (dim : finrank K S ≤ h) (v : Tag t) (z : Blocks t → Tag t) :
    mass (fun x => A x ∧ ¬ near S H (z x) ∧ near (enlarge S v) H (z x) ∧
      Valid (eraseSite t) ok x (z x)) ≤
      ((2^h * (ball t H).card) * (3/4)^(t-r-d/(H-2))) * mass A := by
  let I := S × ↥(ball t H)
  let word (p : I) := (p.1.val + v) + p.2.val
  let F (p : I) (x) := A x ∧ ¬ near S H (word p) ∧ Valid (eraseSite t) ok x (word p)
  have each (p) : mass (F p) ≤ (3/4)^(t-r-d/(H-2)) * mass A := by
    by_cases e : near S H (word p)
    · have zero : mass (F p) = 0 := by simp [F,e,mass,bit]
      rw [zero]
      exact mul_nonneg (by positivity) (mass_nonneg _)
    exact (mono fun _ a => ⟨a.1,a.2.2⟩).trans (distant radius miss stay rows probes e)
  have bound := sum_le_card_nsmul (univ : Finset I) (fun z => mass (F z)) _
    (fun z _ => each z)
  rw [nsmul_eq_mul,card_univ,Fintype.card_prod,Fintype.card_coe,Module.card_eq_pow_finrank (K := K),
    show Fintype.card K = 2 by simp [K,ZMod.card],Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat] at bound
  refine le_trans (mass_union F ?_) (bound.trans ?_)
  · intro x hx
    obtain ⟨p,hp⟩ := first_entry hx.2.1 hx.2.2.1
    have eq : z x = word p := hp
    exact ⟨p,hx.1,eq ▸ hx.2.1,eq ▸ hx.2.2.2⟩
  rw [mul_assoc ((2:ℝ)^h * _)]
  exact mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) dim) (by positivity))
    (mul_nonneg (by positivity) (mass_nonneg _))

#print axioms NameBits.new_near
#print axioms NameBits.fix_probe
end
end NameBits
